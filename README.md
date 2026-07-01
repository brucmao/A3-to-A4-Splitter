# A3 to A4 Splitter (A3 试卷智能 A4 裁切/分割工具)

A utility to split A3 landscape PDF pages (like Chinese school exams/test papers) into two portrait A4 pages. This repository provides both an **interactive, GUI-based web tool** (running entirely client-side) and a **fully automated Python CLI script**.

一个用于将 A3 横向 PDF 页面（如常见的双栏试卷、测试卷）裁切并拆分为两页纵向 A4 页面的工具。本项目同时包含**交互式网页工具**（完全在本地浏览器运行，保障隐私安全）和**全自动 Python 命令行脚本**。

---

## 🌟 Features / 功能特性

### 1. Web Interactive Tool (`split_pdf.html`) / 网页交互工具
* **100% Client-Side / 纯本地运行**: Your PDF files are never uploaded to any server. Complete privacy. (您的文件完全在本地运行处理，不经过任何服务器，确保隐私安全)。
* **Auto-Detection / 智能避让**: Uses `pdf.js` to locate text characters on each page and auto-calculate the optimal vertical split boundary (usually in the middle white gap of the page). (通过解析 PDF 字符坐标，自动计算文字中间的空白间距，实现最佳避让裁切线)。
* **Interactive Tuning / 拖拽微调**: Provides a draggable red splitter line on each page's live preview, allowing you to manually fine-tune the split boundary with instant visual feedback. (在实时预览画布上提供可拖动的红线，支持逐页拖拽或用键盘微调裁切边界，所见即所得)。
* **Modern Dark UI / 现代深色界面**: Sleek dark mode design, rich animations, and user-friendly experience. (精心设计的深色极简风格，流畅的动画交互体验)。

### 2. Python Automation Script (`split_pdf_auto.py`) / Python 自动化脚本
* **Command Line Friendly / 命令行运行**: Great for command-line workflows or batch processing. (适用于脚本集成或自动化运行流程)。
* **Accurate Parsing / 高精度分析**: Uses `pdfplumber` for text bounding box analysis and `pypdf` for fast, lossless page cropping. (利用 `pdfplumber` 进行精确的字符级坐标定位，并使用 `pypdf` 进行无损的高效物理裁剪)。

---

## 🚀 How to Use / 使用方法

### Web Version / 网页版本 (Recommended / 推荐)

1. Open `split_pdf.html` directly in any modern web browser (Chrome, Edge, Firefox, Safari, etc.).
   直接在任何现代浏览器中双击打开 [split_pdf.html](split_pdf.html)。
2. Drag & drop your A3 PDF into the upload area or click to select the file.
   将 A3 PDF 文件拖入虚线上传框，或点击框体选择文件。
3. The tool will automatically parse the characters and suggest a split line.
   工具会自动解析文字排版并生成推荐切分线。
4. (Optional) Drag the red vertical line or use the `+/-` buttons to adjust the split line.
   （可选）拖拽页面预览图中的红线或使用页面顶部的 `+/-` 微调按钮。
5. Click **"Export to A4 PDF" (导出为 A4 PDF)** to download your converted file!
   点击 **"导出为 A4 PDF"** 按钮，浏览器将自动打包并下载转换后的 PDF 文件。

### Python Version / Python 版本

1. Install requirements / 安装依赖:
   ```bash
   pip install pypdf pdfplumber
   ```
2. Run the script / 运行脚本:
   ```bash
   python split_pdf_auto.py path/to/your/input.pdf
   ```
3. The split file will be saved in the same directory as `input_A4.pdf` (裁切后的文件将自动输出在同目录下的 `input_A4.pdf`)。

---

## 📂 Project Structure / 项目结构

* [split_pdf.html](split_pdf.html): The interactive web application. (基于 HTML5 + JS 的浏览器交互工具，依赖外部 `pdf.js` 与 `pdf-lib` 库)
* [split_pdf_auto.py](split_pdf_auto.py): The CLI python script. (基于 `pdfplumber` 与 `pypdf` 的自动化批处理 Python 脚本)
* `textA3.pdf` & `test.A4.pdf`: Sample input and expected output PDFs for testing. (用于开发和测试的样例 PDF 文件)

---

## 🛡️ Privacy / 隐私声明

Both the web tool and the Python script process your PDFs **entirely on your local machine**. No data or documents are sent to external servers.

网页端工具与 Python 脚本的所有 PDF 解析、裁剪和生成工作**完全在您的本地设备上进行**，无任何网络数据上传，绝对保证文件隐私。
