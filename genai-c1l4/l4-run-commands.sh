./venv312/bin/python -m llama_cpp.server \
    --model models/SmolLM2-135M-Instruct-Q8_0.gguf --port 8471 --host 127.0.0.1 \
    > logs/server8471.log 2>&1
./venv312/bin/python smoke/openai_call_l4.py > logs/smoke-openai-call-l4.log 2>&1
