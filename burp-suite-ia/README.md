# Burp Suite + Custom AI Agent (Ollama local)

Configuración de un agente de IA integrado en Burp Suite para apoyo en pentesting,
usando un modelo local (qwen-burp, basado en qwen3:4b) servido con Ollama.

## Por qué no se usó BurpGPT
BurpGPT (edición open source) está archivada y dependía de modelos de OpenAI
descontinuados. La única versión que sigue funcionando es BurpGPT Pro, de pago.

## Cómo reproducirlo
1. Instalar Burp Suite Community Edition.
2. Cargar la extensión Custom AI Agent (Extensions > Add > .jar).
3. Instalar Ollama y crear el modelo: `ollama create qwen-burp -f config/Modelfile`
4. Copiar `config/ollama-override.conf` a `/etc/systemd/system/ollama.service.d/override.conf`
   y reiniciar el servicio: `sudo systemctl daemon-reload && sudo systemctl restart ollama`
5. En la extensión (Settings > AI Backend), configurar:
   - Ollama CLI command: `ollama run qwen-burp`
   - Ollama model: `qwen-burp`
   - Ollama base URL: `http://127.0.0.1:11434`

Ver informe completo en `docs/informe.docx`.
