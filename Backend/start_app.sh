#!/bin/bash

# Chạy app.py ở chế độ background, ghi log vào app.log
nohup python3 app.py > app.log 2>&1 &

nohup ngrok http --url=wise-bird-still.ngrok-free.app 5000 > ngrok.log 2>&1 &
