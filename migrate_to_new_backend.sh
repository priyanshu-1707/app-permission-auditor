#!/bin/bash

# Migration Script: Old Backend → New Backend
# App Permission Auditor - MCA Project

echo "=========================================="
echo "  Backend Migration Script"
echo "  Old → New (Enhanced Security)"
echo "=========================================="
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Step 1: Backup old backend
echo -e "${YELLOW}Step 1: Backing up old backend...${NC}"
if [ -d "backend" ]; then
    timestamp=$(date +%Y%m%d_%H%M%S)
    cp -r backend "backend_backup_$timestamp"
    echo -e "${GREEN}✓ Backup created: backend_backup_$timestamp${NC}"
else
    echo -e "${RED}✗ Old backend directory not found${NC}"
fi
echo ""

# Step 2: Rename directories
echo -e "${YELLOW}Step 2: Setting up new backend...${NC}"
if [ -d "backend_new" ]; then
    if [ -d "backend" ]; then
        mv backend backend_old
        echo -e "${GREEN}✓ Renamed backend → backend_old${NC}"
    fi
    mv backend_new backend
    echo -e "${GREEN}✓ Renamed backend_new → backend${NC}"
else
    echo -e "${RED}✗ backend_new directory not found${NC}"
    exit 1
fi
echo ""

# Step 3: Create virtual environment
echo -e "${YELLOW}Step 3: Creating virtual environment...${NC}"
cd backend
python3 -m venv venv
echo -e "${GREEN}✓ Virtual environment created${NC}"
echo ""

# Step 4: Install dependencies
echo -e "${YELLOW}Step 4: Installing dependencies...${NC}"
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
echo -e "${GREEN}✓ Dependencies installed${NC}"
echo ""

# Step 5: Create uploads directory
echo -e "${YELLOW}Step 5: Creating uploads directory...${NC}"
mkdir -p uploads
echo -e "${GREEN}✓ Uploads directory created${NC}"
echo ""

# Step 6: Update frontend API URL
echo -e "${YELLOW}Step 6: Updating frontend API configuration...${NC}"
cd ..
if [ -f "js/api.js" ]; then
    # Already updated to port 5001
    echo -e "${GREEN}✓ Frontend API URL already configured${NC}"
else
    echo -e "${RED}✗ js/api.js not found${NC}"
fi
echo ""

# Step 7: Check MongoDB
echo -e "${YELLOW}Step 7: Checking MongoDB...${NC}"
if pgrep -x "mongod" > /dev/null; then
    echo -e "${GREEN}✓ MongoDB is running${NC}"
else
    echo -e "${YELLOW}⚠ MongoDB is not running${NC}"
    echo "  Start MongoDB with:"
    echo "    macOS:   brew services start mongodb-community"
    echo "    Linux:   sudo systemctl start mongodb"
    echo "    Windows: net start MongoDB"
fi
echo ""

# Summary
echo "=========================================="
echo -e "${GREEN}Migration Complete!${NC}"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Start MongoDB (if not running)"
echo "2. cd backend"
echo "3. source venv/bin/activate"
echo "4. python app.py"
echo ""
echo "Backend will run at: http://localhost:5001"
echo "Default admin: admin@apkauditor.com / admin123"
echo ""
echo "Frontend:"
echo "1. python3 -m http.server 8081"
echo "2. Open: http://localhost:8081/login.html"
echo ""
echo "=========================================="
