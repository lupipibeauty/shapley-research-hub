import {getLlama, LlamaChatSession} from "node-llama-cpp";
import {createServer} from "node:http";
import {resolve} from "node:path";

const llama = await getLlama({gpu: false});
const model = await llama.loadModel({modelPath: resolve(process.argv[2])});
const context = await model.createContext({contextSize: 1024, threads: 6});
const sequence = context.getSequence();
const name = "Qwen2.5-0.5B-Instruct-Q4_K_M";
const grammar = await llama.createGrammar({grammar: String.raw`root ::= "VERDICT:\nOption 1: " action "\nOption 2: " action
action ::= "Buy" | "Pass"`});
let busy = false;
const server = createServer(async (req, res) => {
    if (req.method !== "POST" || req.url !== "/v1/chat/completions" || busy) {
        res.writeHead(400).end();
        return;
    }
    busy = true;
    try {
        let body = "";
        for await (const chunk of req) body += chunk;
        const data = JSON.parse(body);
        if (data.model !== name) throw Error("Model mismatch");
        const session = new LlamaChatSession({contextSequence: sequence,
            systemPrompt: data.messages[0].content});
        const result = await session.promptWithMeta(data.messages[1].content,
            {temperature: data.temperature, maxTokens: data.max_tokens, grammar});
        session.dispose({disposeSequence: false});
        res.end(JSON.stringify({model: name, choices: [{message: {content: result.responseText},
            finish_reason: result.stopReason}]}));
    } catch (error) {
        console.error(error.message);
        res.writeHead(500).end();
    } finally {
        busy = false;
    }
});
server.listen(8000, "127.0.0.1", () => console.log("Ready"));
