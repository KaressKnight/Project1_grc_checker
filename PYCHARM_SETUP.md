# 🚀 PyCharm Setup Guide

## Step-by-Step Instructions for PyCharm

### Step 1: Download and Extract
1. Download the `grc-compliance-checker` folder
2. Extract the ZIP file to a location you can remember (e.g., Documents, Desktop)

### Step 2: Open in PyCharm
1. Open PyCharm
2. Click **File → Open**
3. Navigate to the extracted `grc-compliance-checker` folder
4. Click **OK**
5. When prompted, click **Trust Project**

### Step 3: Run the Project
1. In the Project panel (left side), find `compliance_checker.py`
2. Right-click on `compliance_checker.py`
3. Select **Run 'compliance_checker'**
4. Watch the output in the terminal at the bottom!

### Step 4: View the Reports
After running, you'll see two new files appear in your project:
- **compliance_report.html** - Right-click → Open in → Browser
- **compliance_report.json** - Click to view the data

### Step 5: Customize Before Uploading to GitHub
1. Open **README.md** and replace:
   - `[Your Name]` with your actual name
   - `@yourusername` with your GitHub username
   - Add your LinkedIn URL
2. Open **LICENSE** and replace `[Your Name]` with your actual name

### Step 6: Upload to GitHub (Easy Way!)

**Option A: Use PyCharm's Built-in Git**
1. In PyCharm: **VCS → Enable Version Control Integration**
2. Select **Git** from the dropdown
3. **VCS → Import into Version Control → Share Project on GitHub**
4. Login to GitHub when prompted
5. Name your repository: `grc-compliance-checker`
6. Make sure it's set to **Public**
7. Click **Share**
8. Done! ✅

**Option B: Manual Upload**
1. Go to GitHub.com
2. Click **New Repository**
3. Name: `grc-compliance-checker`
4. Make it **Public**
5. Choose **MIT License** (it's already in your project!)
6. Click **Create Repository**
7. Upload all your project files

### What to Test
Run these in PyCharm's terminal (bottom of screen):
```bash
python compliance_checker.py
```

You should see:
- ✓ Console output showing checks running
- ✓ Two new files created (JSON and HTML reports)
- ✓ No error messages

### Troubleshooting

**If you get "Python not found":**
- PyCharm → Settings → Project → Python Interpreter
- Make sure Python 3.x is selected

**If you get permission errors on Windows:**
- Right-click PyCharm icon → Run as Administrator

**If imports fail:**
- Don't worry! This project uses only built-in Python modules
- No pip install needed

### Next Steps
1. ✅ Run the project successfully in PyCharm
2. ✅ Customize README.md and LICENSE with your info
3. ✅ Upload to GitHub (make it Public!)
4. ✅ Add the GitHub link to your resume

---

**Need help?** The main README.md has more details about what the project does!
