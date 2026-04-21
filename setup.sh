#!/bin/bash

echo "╔══════════════════════════════════════════════════════════════════════════════╗"
echo "║          SMART COLLEGE PARKING SYSTEM - AUTOMATED SETUP                      ║"
echo "╚══════════════════════════════════════════════════════════════════════════════╝"
echo ""

echo "[1/6] Setting up Python virtual environment..."
cd backend
python3 -m venv venv
source venv/bin/activate
echo "✅ Virtual environment created"

echo ""
echo "[2/6] Installing Python dependencies..."
pip install -r requirements.txt
echo "✅ Dependencies installed"

echo ""
echo "[3/6] Generating synthetic dataset..."
python data/generate_dataset.py
echo "✅ Dataset generated"

echo ""
echo "[4/6] Training RL algorithms (this may take 15-20 minutes)..."
python training/train_all.py
echo "✅ Training complete"

echo ""
echo "[5/6] Generating evaluation graphs..."
python evaluation/compare_algorithms.py
echo "✅ Evaluation complete"

echo ""
echo "[6/6] Setting up frontend..."
cd ../frontend
npm install
echo "✅ Frontend dependencies installed"

echo ""
echo "╔══════════════════════════════════════════════════════════════════════════════╗"
echo "║                          SETUP COMPLETE! 🎉                                  ║"
echo "╚══════════════════════════════════════════════════════════════════════════════╝"
echo ""
echo "To start the application:"
echo ""
echo "1. Start Backend (in one terminal):"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   python api/app.py"
echo ""
echo "2. Start Frontend (in another terminal):"
echo "   cd frontend"
echo "   npm start"
echo ""
echo "Your dashboard will open at http://localhost:3000"
echo ""
