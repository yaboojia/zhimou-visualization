# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a **document repository for graduation thesis materials** for the 2026 graduating class of the Software Technology major (软件技术专业) at the Business Intelligence College (商务智能学院). It is NOT a software codebase but rather contains templates, guidelines, and reference materials for students completing their graduation thesis.

## Directory Structure

```
2026届毕业论文各项文件（发给学生）/           # Main folder with all thesis materials
├── 最后材料提交范例：20162030101陈杰（毕业论文材料）/  # Example submission (student: 陈杰)
│   ├── 20162030101陈杰（系统源码）/          # Source code folder (example structure)
│   ├── 20162030101陈杰（论文）.docx          # Thesis document example
│   ├── 20162030101陈杰（论文手册）.docx      # Thesis handbook example
│   ├── 20162030101陈杰（答辩PPT）.pptx       # Defense presentation example
│   ├── 20162030101陈杰（系统安装说明书）.docx # System installation manual example
│   └── 20162030101陈杰（演示视频）.mp4       # Demo video example
├── 附件1：理工类毕业论文格式说明（正式）.doc   # Attachment 1: Thesis formatting guidelines
├── 附件2：毕业论文额外格式统一说明.doc       # Attachment 2: Additional formatting requirements
├── 附件3：论文框架(2026) -- 大数据分析可视化展现系统开发.doc  # Attachment 3a: Framework - Big Data/Visualization
├── 附件3：论文框架(2026) -- 全栈.doc         # Attachment 3b: Framework - Full Stack Development
├── 附件6-商务智能学院2026届毕业论文（设计）选题汇总表.xls  # Attachment 6: Thesis topic assignments
├── 附件7：毕业论文手册（吕丽华答辩小组）.doc  # Attachment 7a: Thesis handbook template (Group: 吕丽华)
├── 附件7：毕业论文手册（朱颖答辩小组）.doc    # Attachment 7b: Thesis handbook template (Group: 朱颖)
├── 附件8：软件技术论文答辩流程（给学生）.docx # Attachment 8: Defense process instructions
├── 附件9：软件技术系统演示视频录制说明（给学生）.docx   # Attachment 9: Video recording requirements
└── ！！！重要：毕业论文告学生书.docx         # Important notice to students
```

## Thesis Requirements Summary

### Two Thesis Tracks Available
1. **Big Data Analysis & Visualization System Development** (大数据分析可视化展现系统开发)
2. **Full Stack Development** (全栈)

### Required Submissions for Defense
Students must submit to their advisor before being allowed to participate in defense:

1. **Complete Project Source Code** (能够运行的完整项目源码)
   - Must include database files
   - Must include any special plugins used
   - Clear folder structure required
   - Remove dependency packages before submission

2. **System Demonstration Video** (系统演示录屏)
   - Duration: 6-10 minutes (not less than 6, preferably not more than 8)
   - Student must appear in picture-in-picture format (bottom-right corner)
   - Professional appearance required (no pajamas, neat background)
   - Content: Self-introduction, system overview, login demonstration, CRUD operations, highlight features
   - File format: .mp4, under 50MB
   - Naming: `LongStudentIDName（演示视频）.mp4`
   - Recording software: ApowerREC or EV录屏 recommended

3. **Thesis Document** (毕业论文)
   - Must follow the provided framework (附件3)
   - Screenshots must be clear, code must NOT be screenshots
   - Format compliance is mandatory for defense eligibility
   - Print one copy for defense

4. **Thesis Handbook** (论文手册)
   - Use template from assigned defense group (附件7)
   - Print one copy
   - Include defense record forms (5 sheets for 吕丽华 group, 4 for 朱颖 group)

5. **Defense PPT** (答辩PPT) - Required for students seeking excellent rating

6. **System Installation Manual** (系统安装说明书) - Required for excellent rating

### Defense Process

1. **Environment Setup** (morning of defense day)
   - Students install their system on school lab computers
   - Must run locally (no remote access)
   - Must demonstrate with internet disconnected

2. **Defense Session**
   - System demonstration and explanation
   - Teacher Q&A
   - Students who fail first defense get second chance (max grade: medium/中等)
   - Unexcused absence results in failing grade

3. **Post-Defense Submission**
   - Submit revised thesis and handbook to DingTalk group
   - Folder naming: `StudentIDName（毕业论文）`

### Important Deadlines

- Defense typically held late May to early June
- All materials must be submitted before advisor uploads to DingTalk defense group
- Late submissions may affect defense eligibility

### File Naming Conventions

Example format: `20162030101陈杰（文件类型）`

File types:
- `（系统源码）` - Source code
- `（演示视频）` - Demo video
- `（答辩PPT）` - Defense PPT
- `（论文）` - Thesis document
- `（论文手册）` - Thesis handbook
- `（系统安装说明书）` - Installation manual

## Working with This Repository

- **All documents are in Chinese** - This is a Chinese university's thesis repository
- **Binary files** - Most files are Microsoft Word (.doc/.docx) or Excel (.xls) formats
- **No build/test commands** - This is a document repository, not a codebase
- **Reference materials only** - Students copy templates and create their own submissions

## Key Constraints

1. **Thesis topics are FIXED** - Students cannot change their assigned project content
2. **Format compliance is mandatory** - Non-compliant formats = no defense eligibility
3. **Framework must be followed** - Students fill content into the provided framework structure
4. **Local demonstration required** - Systems must run on school lab computers without internet
