@echo off
ngrok-asgi uvicorn BotServer:app --port 80 --authtoken 2vxaaJebhA4Y2b4Akq2ZQR2tsJz_3XuLFJ8Bb3FPqPoeDmVR3 --domain happy-obliging-coral.ngrok-free.app

pause
