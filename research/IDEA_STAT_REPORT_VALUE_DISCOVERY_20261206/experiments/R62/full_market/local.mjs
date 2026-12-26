// CPU adapter for the local model. The Python side owns the market and payments.

import {createServer} from "node:http";
import {resolve} from "node:path";
import {fileURLToPath} from "node:url";

export function combinations(prices, budget) {
    if (!Array.isArray(prices) || prices.length > 12 || !Number.isFinite(budget) ||
        budget < 0 || prices.some(p => !Number.isFinite(p) || p < 0)) {
        throw Error("Invalid prices or budget (at most 12 offers)");
    }
    const choices = ["0"];
    function extend(start, remaining, chosen) {
        for (let i = start; i < prices.length; i++) {
            if (prices[i] > remaining) continue;
            const next = [...chosen, i + 1];
            choices.push(next.join(","));
            extend(i + 1, remaining - prices[i], next);
        }
    }
    extend(0, budget, []);
    return choices;
}

async function serve() {
    const {getLlama, LlamaChatSession} = await import("node-llama-cpp");
    const [path, port, name, threads] = process.argv.slice(2);
    const llama = await getLlama({gpu: false});
    const model = await llama.loadModel({modelPath: resolve(path)});
    const context = await model.createContext({contextSize: 1024, threads: Number(threads)});
    const sequence = context.getSequence();
    let busy = false;
    const server = createServer(async (req, res) => {
        if (req.method !== "POST" || req.url !== "/v1/chat/completions" || busy) {
            res.writeHead(400).end();
            return;
        }
        busy = true;
        let session;
        try {
            let body = "";
            for await (const chunk of req) body += chunk;
            const data = JSON.parse(body);
            if (data.model !== name) throw Error("Model mismatch");
            const options = {temperature: data.temperature, maxTokens: data.max_tokens};
            if (data.purchase) {
                const choices = combinations(data.purchase.prices, data.purchase.budget);
                const rules = choices.map(choice => {
                    const ids = choice.split(",").map(Number);
                    const verdict = data.purchase.prices.map((_, i) => ids.includes(i + 1) ? "Buy" : "Pass");
                    const lines = verdict.map((action, i) => "Option " + (i+1) + ": " + action);
                    return JSON.stringify(["VERDICT:", ...lines].join("\n"));
                }).join(" | ");
                options.grammar = await llama.createGrammar({grammar: "root ::= " + rules});
            } else {
                options.customStopTriggers = ["\n"];
            }
            session = new LlamaChatSession({contextSequence: sequence,
                systemPrompt: data.messages[0].content});
            const result = await session.promptWithMeta(data.messages[1].content, options);
            res.setHeader("Content-Type", "application/json");
            res.end(JSON.stringify({model: name, choices: [{message: {content: result.responseText},
                finish_reason: result.stopReason}]}));
        } catch (error) {
            console.error(error.message);
            res.writeHead(500).end();
        } finally {
            session?.dispose({disposeSequence: false});
            busy = false;
        }
    });
    server.listen(Number(port), "127.0.0.1", () => console.log("Ready"));
}

if (process.argv[1] === fileURLToPath(import.meta.url)) await serve();
