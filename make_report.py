import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_DIR = os.path.expanduser("~/coal_project")

# ============================================================
# 1. DIAGRAMS GENERATE KARO (Block Diagram & Flow Chart)
# ============================================================
def make_block_diagram():
    fig, ax = plt.subplots(figsize=(9, 2.2))
    ax.axis('off')
    boxes = [
        ("ASSEMBLY INPUT\n(.s Files)", 0.02, 0.35),
        ("PARSER &\nFEATURE EXTRACTOR", 0.26, 0.35),
        ("CORE ENGINE\n(NASM ASM + RULES)", 0.50, 0.55),
        ("AI CLASSIFIER\n(Decision Tree)", 0.50, 0.10),
        ("REPORT\n(TXT / HTML)", 0.78, 0.35),
    ]
    for text, x, y in boxes:
        rect = patches.FancyBboxPatch((x, y), 0.18, 0.45, boxstyle="round,pad=0.02",
                                      linewidth=1.5, edgecolor='black', facecolor='#f0f4f8')
        ax.add_patch(rect)
        ax.text(x + 0.09, y + 0.225, text, ha='center', va='center', fontsize=8.5, fontweight='bold')

    arrows = [
        ((0.20, 0.575), (0.26, 0.575)),
        ((0.44, 0.65), (0.50, 0.70)),
        ((0.44, 0.50), (0.50, 0.32)),
        ((0.68, 0.575), (0.78, 0.575)),
    ]
    for start, end in arrows:
        ax.annotate('', xy=end, xytext=start, arrowprops=dict(arrowstyle='->', lw=1.8))
    plt.tight_layout()
    path = os.path.join(OUT_DIR, "fig1_block.png")
    plt.savefig(path, dpi=200)
    plt.close()
    return path

def make_flow_chart():
    fig, ax = plt.subplots(figsize=(6.5, 7.5))
    ax.axis('off')
    steps = [
        ("START", 0.90),
        ("Load x86-64 Assembly File (.s)", 0.78),
        ("Parse Labels, CALL/RET, Registers", 0.66),
        ("Track Stack Offset & Callee-Saved Pushes", 0.54),
        ("Check ABI Rules & NASM Alignment Module", 0.42),
        ("Extract Features & Run AI Decision Tree", 0.30),
        ("Aggregate Violations & AI Risk Score", 0.18),
        ("Generate TXT / HTML Report", 0.06),
    ]
    for text, y in steps:
        rect = patches.FancyBboxPatch((0.2, y), 0.6, 0.08, boxstyle="round,pad=0.02",
                                      linewidth=1.4, edgecolor='black', facecolor='#e8f4f8')
        ax.add_patch(rect)
        ax.text(0.5, y + 0.04, text, ha='center', va='center', fontsize=9.5, fontweight='bold')
    for i in range(len(steps) - 1):
        y1 = steps[i][1]
        y2 = steps[i+1][1] + 0.08
        ax.annotate('', xy=(0.5, y2), xytext=(0.5, y1),
                    arrowprops=dict(arrowstyle='->', lw=1.5))
    plt.tight_layout()
    path = os.path.join(OUT_DIR, "fig2_flow.png")
    plt.savefig(path, dpi=200)
    plt.close()
    return path

# ============================================================
# 2. DOCX HELPERS
# ============================================================
def set_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Faculty Of Computer Science, University of south Asia, Lahore, Pakistan")
    run.font.size = Pt(9)
    run.font.name = "Times New Roman"

def add_page_break(doc):
    doc.add_page_break()

def add_heading_center(doc, text, size=20):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(size)
    r.font.name = "Times New Roman"
    return p

def add_section_title(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(18)
    r.font.name = "Times New Roman"
    doc.add_paragraph()

def add_body(doc, text, bold=False, italic=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    r.font.size = Pt(11.5)
    r.font.name = "Times New Roman"
    r.bold = bold
    r.italic = italic
    return p

def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style='List Bullet')
        r = p.add_run(item)
        r.font.size = Pt(11.5)
        r.font.name = "Times New Roman"

def add_code_block(doc, code):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.3)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(code)
    r.font.name = "Courier New"
    r.font.size = Pt(8.5)

def add_table(doc, headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = h
        for p in hdr[i].paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.size = Pt(10)
                r.font.name = "Times New Roman"
    for row in rows:
        cells = table.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = str(val)
            for p in cells[i].paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9.5)
                    r.font.name = "Times New Roman"
    doc.add_paragraph()

# ============================================================
# 3. BUILD DOCUMENT
# ============================================================
def build_report():
    fig1 = make_block_diagram()
    fig2 = make_flow_chart()

    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    set_footer(section)

    # ---------- PAGE 1: COVER ----------
    logo_path = os.path.join(OUT_DIR, "logo.png")
    if os.path.exists(logo_path):
        doc.add_picture(logo_path, width=Inches(1.8))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    else:
        add_heading_center(doc, "USA", size=36)
    doc.add_paragraph()
    add_heading_center(doc, "AI-Based Assembly Procedure Call and", size=22)
    add_heading_center(doc, "Calling-Convention Analyzer", size=22)
    doc.add_paragraph()
    add_heading_center(doc, "Faculty Of Computer Science, University of south Asia, Lahore, Pakistan", size=12)
    add_page_break(doc)

    # ---------- PAGE 2: GROUP MEMBERS ----------
    add_heading_center(doc, "Faculty of Computer Science", size=14)
    add_heading_center(doc, "Project Report", size=16)
    add_heading_center(doc, "Group Members", size=14)
    doc.add_paragraph()
    add_table(doc,
        ["Name", "Roll #", "Program", "e-Mail", "Phone #"],
        [["Muhammad Talha Tariq", "B-30149", "BSCS", "b-30149@student.usa.edu.pk", "+92-3xx-xxxxxxx"]]
    )
    add_body(doc, "Faculty Of Computer Science, University of south Asia, Lahore, Pakistan")
    add_page_break(doc)

    # ---------- PAGE 3: APPROVAL ----------
    add_heading_center(doc, "APPROVAL", size=18)
    for role in ["DEAN of CS Department", "Project Head of CS Department",
                 "HEAD of CS DEPARTMENT", "Instructor Name (Sir Zaid Bin Javaid)"]:
        p = doc.add_paragraph()
        r = p.add_run(f"{role}\nName:\nDate: ____\nSignature: ____\n")
        r.font.size = Pt(11.5)
        r.font.name = "Times New Roman"
    add_page_break(doc)

    # ---------- PAGE 4: CERTIFICATE OF ORIGINALITY ----------
    add_heading_center(doc, "Certificate of Originality", size=16)
    add_body(doc, "This is to certify that I have completed my project named:")
    add_body(doc, "AI-Based Assembly Procedure Call and Calling-Convention Analyzer", bold=True)
    add_body(doc, "At the University of South Asia to partial fulfilment of the requirements for the Semester of BSCS.")
    add_body(doc, "I agree to submit this project for evaluation for potential inclusion in the assessment of my academic program. I confirm that this project has not been presented elsewhere for evaluation.")
    add_body(doc, "I further certify that the aforementioned project represents my independent and original work. I appropriately acknowledged all sources from which ideas and excerpts have been drawn. My project is devoid of any plagiarism, and I have not infringed upon the copyrights of others.")
    add_body(doc, "I hereby transfer all rights of the project to the academic institution for assessment purposes.")
    add_table(doc, ["Name", "Signature", "Thumb"], [["Muhammad Talha Tariq", "", ""]])
    add_page_break(doc)

    # ---------- PAGE 5: ACKNOWLEDGMENTS ----------
    add_heading_center(doc, "Acknowledgments", size=16)
    add_body(doc, "All praises to Almighty ALLAH Who made me able to complete this project. I thank wholeheartedly Sir Zaid Bin Javaid for selecting my project and constantly motivating me for doing better. I am very thankful for his valuable suggestions, guidance, and encouragement. I would also like to thank the project committee for providing enough time and resources to complete this project in time.")
    add_body(doc, "Finally, I highly acknowledge the Computer Science Department of USA for giving me an opportunity to work on this project.")
    add_page_break(doc)

    # ---------- PAGE 6: DEDICATION ----------
    add_heading_center(doc, "Dedication", size=16)
    add_body(doc, "I dedicate this project to ALLAH Almighty, my creator, my source of inspiration, knowledge, and wisdom. After ALLAH Almighty, I want to dedicate this project to my parents and project supervisor for their support, wishes, understanding, and who helped me wherever and whenever I faced difficulty. I am very grateful to all teachers whose encouragement and motivation ensured successful completion of my project.")
    add_page_break(doc)

    # ---------- PAGE 7: ABSTRACT ----------
    add_heading_center(doc, "Abstract", size=16)
    add_body(doc, "Procedure calls and calling conventions form the backbone of how functions interact at the machine level. Understanding argument passing, register usage, stack-frame creation, return-value handling, and the System V AMD64 ABI is essential for students of Computer Organization and Assembly Language. Existing tools often hide these details behind high-level abstractions or require complex binary analysis frameworks.")
    add_body(doc, "This project presents an AI-Based Assembly Procedure Call and Calling-Convention Analyzer that examines x86-64 Assembly code to identify procedure calls, analyze calling conventions, track register and stack usage across calls, and detect deviations or potential issues. The core low-level inspection module is implemented in x86-64 NASM Assembly Language for precise inspection of stack alignment and register preservation masks. An Artificial Intelligence component (Decision Tree classifier) assists by classifying calling patterns, predicting convention adherence, and highlighting anomalies.")
    add_body(doc, "Key Computer Organization concepts applied include CPU registers (RDI, RSI, RDX, RCX, R8, R9, RAX, RSP, RBP), the instruction execution cycle, stack organization, calling conventions (System V AMD64 ABI), data representation, and hardware-software interaction. The system produces TXT and HTML diagnostic reports with measurable confidence scores.")
    add_page_break(doc)

    # ---------- PAGE 8: PROOF READING CERTIFICATE ----------
    add_heading_center(doc, "Proof Reading Certificate", size=16)
    add_body(doc, "It is to certify that I have read the document meticulously and circumspectly. I am convinced that the resultant project does not contain any spelling, punctuation, or grammatical mistakes. As much as expected from the graduating students at the bachelor's level. All in all, I find the document well organized.")
    add_body(doc, "Sir Zaid Bin Javaid\nLecturer / Lab Lecturer\nDepartment of Computer Science\nUniversity of South Asia.", bold=True)
    add_page_break(doc)

    # ---------- PAGE 9: TABLE OF CONTENTS ----------
    add_heading_center(doc, "TABLE OF CONTENTS", size=16)
    toc = [
        ("TABLE OF CONTENTS", "9"), ("LIST OF FIGURES", "10"),
        ("INTRODUCTION", "11"), ("HISTORY & BACKGROUND", "12"),
        ("LITERATURE REVIEW", "13"), ("MOTIVATION", "14"),
        ("PROBLEM STATEMENT", "15"), ("GOALS", "16"),
        ("OBJECTIVES", "17"), ("METHODOLOGY", "18"),
        ("BLOCK DIAGRAM", "19"), ("FLOW CHART", "20"),
        ("MATHEMATICAL MODELLING", "21"), ("DESIGN AND PROPOSED METHOD", "22"),
        ("CODE", "23"), ("RESULTS AND DISCUSSION", "24"),
        ("COMPARISON TABLE", "25"), ("ADVANTAGES", "26"),
        ("DISADVANTAGES", "27"), ("APPLICATIONS", "28"),
        ("ACCOMPLISHMENTS SUMMARY", "29"), ("FUTURE WORK RECOMMENDATIONS", "30"),
        ("CONCLUSIONS", "31"), ("REFERENCES", "32"),
    ]
    add_table(doc, ["Section", "Page"], toc)
    add_page_break(doc)

    # ---------- PAGE 10: LIST OF FIGURES ----------
    add_heading_center(doc, "List of Figures", size=16)
    add_body(doc, "Figure 1: Block Diagram showing Functional Modules")
    add_body(doc, "Figure 2: Flow Chart of Analysis Pipeline and Decision Making")
    add_page_break(doc)

    # ---------- PAGE 11: INTRODUCTION ----------
    add_section_title(doc, "Introduction")
    add_body(doc, "At the machine level, functions communicate via a strict contract known as the calling convention. On x86-64 Linux systems, the System V AMD64 ABI defines how arguments are passed in registers RDI, RSI, RDX, RCX, R8, and R9, how the return value is stored in RAX, how the stack pointer (RSP) must remain 16-byte aligned before a CALL instruction, and how callee-saved registers (RBX, RBP, R12-R15) must be preserved.")
    add_body(doc, "Students of Computer Organization and Assembly Language frequently struggle to connect high-level C function calls with the actual register and stack state. This project provides an educational, transparent analyzer that parses x86-64 assembly, applies deterministic ABI rules, invokes an actual NASM assembly module for bitwise stack/register checks, and uses a trained Decision Tree AI model to classify code as SAFE or RISKY.")
    add_page_break(doc)

    # ---------- PAGE 12: HISTORY & BACKGROUND ----------
    add_section_title(doc, "History & Background")
    add_body(doc, "Early computing architectures relied on stack-based argument passing for all procedure calls. As x86-64 evolved, hardware register files expanded and the System V AMD64 ABI was standardized to pass the first six integer/pointer arguments directly in registers, drastically reducing memory traffic.")
    add_body(doc, "Debugging tools such as GDB, objdump, and Valgrind expose low-level machine state, but they are complex for undergraduate coursework. With the rise of lightweight machine learning, hybrid static analyzers can combine deterministic ABI rules with pattern-based risk classification to teach low-level concepts effectively.")
    add_page_break(doc)

    # ---------- PAGE 13: LITERATURE REVIEW ----------
    add_section_title(doc, "Literature Review")
    add_body(doc, "The System V Application Binary Interface (AMD64 Architecture Processor Supplement) is the authoritative reference for calling conventions. Standard textbooks such as Computer Systems: A Programmer's Perspective (Bryant & O'Hallaron) and Patterson & Hennessy emphasize stack frames, CALL/RET mechanics, and register preservation.")
    add_body(doc, "Traditional binary instrumentation frameworks (e.g., DynamoRIO, Pin) offer deep analysis but require heavy setup. Educational tools often overlook automated ABI violation reporting. This project bridges that gap using a hybrid NASM assembly + Python + Decision Tree architecture.")
    add_page_break(doc)

    # ---------- PAGE 14: MOTIVATION ----------
    add_section_title(doc, "Motivation")
    add_body(doc, "The main motivation is the educational gap between textbook diagrams of stack frames and real assembly code produced by GCC. When a student clobbers RBX without pushing it or misaligns RSP before CALL, the program crashes with cryptic segfaults. Having an automated analyzer that pinpoints the exact line and rule violation accelerates learning and debugging.")
    add_page_break(doc)

    # ---------- PAGE 15: PROBLEM STATEMENT ----------
    add_section_title(doc, "Problem Statement")
    add_body(doc, "Undergraduate students lack a lightweight tool that transparently inspects x86-64 procedure calls, tracks register argument passing (RDI-R9), verifies callee-saved register preservation, checks 16-byte stack alignment before CALL, and predicts anomalies using AI without requiring heavy binary-analysis frameworks.")
    add_page_break(doc)

    # ---------- PAGE 16: GOALS ----------
    add_section_title(doc, "Goals")
    add_bullets(doc, [
        "Identify and analyze CALL/RET sequences and stack frames in x86-64 assembly.",
        "Implement core low-level alignment and bitmask checking in NASM x86-64 Assembly.",
        "Integrate a lightweight Decision Tree AI classifier to predict ABI compliance.",
        "Generate clear TXT and HTML diagnostic reports for educational demonstration.",
        "Demonstrate hardware-software interaction via registers and stack memory."
    ])
    add_page_break(doc)

    # ---------- PAGE 17: OBJECTIVES ----------
    add_section_title(doc, "Objectives")
    add_bullets(doc, [
        "Parse x86-64 assembly files and extract function boundaries and instructions.",
        "Normalize 32-bit/64-bit register names (e.g., EBX -> RBX) for ABI checking.",
        "Detect register clobbers (RBX, R12-R15) without save/restore.",
        "Verify 16-byte stack alignment (RSP % 16 == 0) before every CALL instruction.",
        "Verify RBP push/pop balance and RAX/EAX return value placement.",
        "Train and evaluate a Decision Tree model on labeled assembly functions.",
        "Build and link a NASM shared library (libabi.so) callable from Python ctypes.",
        "Produce automated reports showing AI confidence and line-level violations."
    ])
    add_page_break(doc)

    # ---------- PAGE 18: METHODOLOGY ----------
    add_section_title(doc, "Methodology")
    add_body(doc, "The project follows a modular hybrid methodology:")
    add_bullets(doc, [
        "Input Acquisition: x86-64 assembly files (.s) generated via gcc -S or written in NASM.",
        "Parsing & Tokenization (parser.py): Extracts functions, opcodes, and registers.",
        "Rule Engine (rules.py): Tracks stack_offset (+8/-8), callee-saved pushes/pops, and CALL alignment.",
        "Assembly Core (check_abi.asm + wrapper.c): NASM functions get_rsp, check_stack_alignment, check_callee_saved linked into libabi.so.",
        "Feature Extraction & AI (features.py + train_model.py): Extracts 12 numeric features and trains a Decision Tree (scikit-learn).",
        "Reporting (report.py): Generates structured TXT and HTML reports."
    ])
    add_page_break(doc)

    # ---------- PAGE 19: BLOCK DIAGRAM ----------
    add_section_title(doc, "Block Diagram")
    add_body(doc, "The system consists of five functional modules working together from raw assembly input to final diagnostic report:")
    doc.add_picture(fig1, width=Inches(6.0))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_body(doc, "Figure 1: Block Diagram showing Functional Modules", italic=True)
    add_page_break(doc)

    # ---------- PAGE 20: FLOW CHART ----------
    add_section_title(doc, "Flow Chart")
    doc.add_picture(fig2, width=Inches(4.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_body(doc, "Figure 2: Flow Chart of Analysis Pipeline and Decision Making", italic=True)
    add_page_break(doc)

    # ---------- PAGE 21: MATHEMATICAL MODELLING ----------
    add_section_title(doc, "Mathematical Modelling")
    add_body(doc, "1. Stack Offset Tracking Model:")
    add_body(doc, "offset(t) = sum(push: +8) + sum(sub rsp, k: +k) - sum(pop: -8) - sum(add rsp, k: -k)", italic=True)
    add_body(doc, "2. 16-Byte Alignment Condition before CALL:")
    add_body(doc, "Aligned(t) = 1 if (offset(t) mod 16 == 0) else 0", italic=True)
    add_body(doc, "3. Callee-Saved Bitmask Verification (implemented in NASM):")
    add_body(doc, "overlap = saved_mask AND used_mask; Compliant = 1 if overlap == used_mask else 0", italic=True)
    add_body(doc, "4. Feature Vector for AI Classifier:")
    add_body(doc, "F = [num_instructions, num_push, num_pop, num_calls, num_mov, num_arithmetic, callee_saved_used, callee_saved_saved, arg_regs_used, uses_rax, stack_adjust_total, rbp_balanced]", italic=True)
    add_page_break(doc)

    # ---------- PAGE 22: DESIGN AND PROPOSED METHOD ----------
    add_section_title(doc, "Design and Proposed Method")
    add_body(doc, "The architecture separates low-level hardware inspection from high-level orchestration:")
    add_bullets(doc, [
        "src/parser.py: Reads .s files, strips comments, detects function labels and instructions, extracts registers via regex.",
        "src/rules.py: Normalizes register widths and enforces System V AMD64 ABI rules.",
        "src/check_abi.asm: NASM x86-64 module implementing get_rsp, check_stack_alignment, and check_callee_saved.",
        "src/wrapper.c: C interface compiled into shared library src/libabi.so.",
        "src/features.py: Converts instruction lists into 12-dimensional feature vectors.",
        "ai/train_model.py: Trains DecisionTreeClassifier (scikit-learn) with train/test split and saves ai/model.pkl.",
        "src/analyzer.py & src/report.py: Runs full analysis and exports TXT/HTML reports."
    ])
    add_page_break(doc)

    # ---------- PAGE 23: CODE ----------
    add_section_title(doc, "Code")
    add_body(doc, "1. Core NASM x86-64 Assembly Module (src/check_abi.asm):", bold=True)
    add_code_block(doc, """global check_stack_alignment
global check_callee_saved
global get_rsp

section .text
get_rsp:
    mov rax, rsp
    ret

check_stack_alignment:
    mov rax, rdi
    and rax, 15
    cmp rax, 0
    sete al
    movzx rax, al
    ret

check_callee_saved:
    mov rax, rdi
    and rax, rsi
    cmp rax, rsi
    sete al
    movzx rax, al
    ret""")

    add_body(doc, "2. ABI Rule Engine Core Logic (src/rules.py):", bold=True)
    add_code_block(doc, """if op.startswith('call'):
    if stack_offset % 16 != 0:
        violations.append(f"Line {i}: Stack not 16-byte aligned before CALL (offset={stack_offset}) [Stack Misalignment]")

if op.startswith('mov') and regs:
    dest = regs[-1]
    if dest in CALLEE_SAVED and dest not in saved_regs and dest != 'rbp':
        violations.append(f"Line {i}: {dest.upper()} (callee-saved) used without save [Register Clobber]")""")
    add_page_break(doc)

    # ---------- PAGE 24: RESULTS AND DISCUSSION ----------
    add_section_title(doc, "Results and Discussion")
    add_body(doc, "The analyzer was tested on both valid and deliberately flawed x86-64 assembly functions. Below are the observed outputs:")
    add_table(doc,
        ["Sample File", "Function", "Detected Violation / Status", "AI Label"],
        [
            ["samples/correct_1.s", "add_numbers", "ABI COMPLIANT (No violations)", "SAFE (100%)"],
            ["samples/bad_1.s", "bad_function", "Line 4: RBX clobbered without save", "RISKY (100%)"],
            ["samples/bad_2.s", "misaligned_call", "Line 5: Stack not 16-byte aligned (offset=24)", "RISKY (100%)"],
            ["samples/bad_3.s", "bad_rbp", "RBP pushed but never popped", "RISKY (100%)"],
            ["samples/bad_4.s", "seven_args_bad", "Line 3: R12 clobbered without save", "RISKY (100%)"],
            ["samples/bad_5.s", "bad_return", "Line 3: RBX clobbered without save", "RISKY (100%)"],
            ["samples/correct_2.s", "good_with_rbx", "ABI COMPLIANT (RBX properly saved)", "SAFE (100%)"],
            ["samples/correct_3.s", "six_args", "ABI COMPLIANT (6 arg regs RDI-R9)", "SAFE (100%)"],
        ]
    )
    add_body(doc, "Feature importance from the trained Decision Tree showed num_push (0.375), arg_regs_used (0.357), and callee_saved_used (0.268) as the primary predictors of ABI compliance.")
    add_page_break(doc)

    # ---------- PAGE 25: COMPARISON TABLE ----------
    add_section_title(doc, "Comparison Table")
    add_table(doc,
        ["Feature", "GDB / objdump", "Valgrind", "Proposed Analyzer"],
        [
            ["Educational ABI Focus", "Low (manual inspection)", "Low", "High (System V AMD64 ABI)"],
            ["Automated Violation Report", "No", "Partial (memory only)", "Yes (Line-level + TXT/HTML)"],
            ["AI Risk Classification", "No", "No", "Yes (Decision Tree)"],
            ["Core Module in NASM Asm", "N/A", "No", "Yes (check_abi.asm)"],
            ["Ease of Use for Students", "Complex", "Heavy setup", "Lightweight CLI"]
        ]
    )
    add_page_break(doc)

    # ---------- PAGE 26-28: ADVANTAGES, DISADVANTAGES, APPLICATIONS ----------
    add_section_title(doc, "Advantages")
    add_bullets(doc, [
        "Provides transparent, line-by-line insight into x86-64 calling conventions.",
        "Combines real NASM x86-64 Assembly with Python and AI for a hybrid learning tool.",
        "Automatically generates both TXT and styled HTML diagnostic reports.",
        "Lightweight and runs in standard Linux/WSL2 environments.",
        "Clearly demonstrates register, stack frame, and ABI concepts for COAL."
    ])
    add_page_break(doc)

    add_section_title(doc, "Disadvantages")
    add_bullets(doc, [
        "Scope is focused on educational assembly snippets rather than huge stripped binaries.",
        "AI accuracy depends on the size and diversity of labeled training samples.",
        "Currently targets System V AMD64 ABI (Linux), not Microsoft x64 ABI."
    ])
    add_page_break(doc)

    add_section_title(doc, "Applications")
    add_bullets(doc, [
        "Computer Organization & Assembly Language lab instruction and grading assistance.",
        "Low-level debugging of hand-written NASM/GAS assembly functions.",
        "Pre-checking inline assembly blocks in C/C++ for ABI safety.",
        "Research prototyping for hybrid static + ML binary analysis."
    ])
    add_page_break(doc)

    # ---------- PAGE 29: ACCOMPLISHMENTS ----------
    add_section_title(doc, "Accomplishments Summary")
    add_bullets(doc, [
        "Built complete x86-64 assembly parser and register normalizer.",
        "Implemented deterministic System V AMD64 ABI rules engine.",
        "Implemented and linked NASM x86-64 assembly core (check_abi.asm -> libabi.so).",
        "Trained Decision Tree AI model with feature importance analysis.",
        "Generated automated TXT/HTML reports for correct and flawed samples."
    ])
    add_page_break(doc)

    # ---------- PAGE 30: FUTURE WORK ----------
    add_section_title(doc, "Future Work Recommendations")
    add_bullets(doc, [
        "Expand dataset to 500+ functions and test deeper ML models (Random Forest / MLP).",
        "Support Windows Microsoft x64 calling convention (RCX, RDX, R8, R9).",
        "Integrate disassembly directly from ELF binaries using objdump parsing.",
        "Add graphical GUI dashboard for interactive stage-by-stage stack visualization."
    ])
    add_page_break(doc)

    # ---------- PAGE 31: CONCLUSIONS ----------
    add_section_title(doc, "Conclusions")
    add_body(doc, "The AI-Based Assembly Procedure Call and Calling-Convention Analyzer successfully bridges theoretical Computer Organization concepts and practical x86-64 assembly implementation. By combining deterministic ABI verification, an actual NASM x86-64 assembly core, and a Decision Tree AI classifier, the tool accurately identifies register clobbers, stack misalignments, and prologue/epilogue errors while producing clear diagnostic reports.")
    add_page_break(doc)

    # ---------- PAGE 32: REFERENCES ----------
    add_section_title(doc, "References")
    refs = [
        "[1] System V Application Binary Interface - AMD64 Architecture Processor Supplement.",
        "[2] Intel 64 and IA-32 Architectures Software Developer's Manual.",
        "[3] Bryant & O'Hallaron, Computer Systems: A Programmer's Perspective (CS:APP).",
        "[4] Patterson & Hennessy, Computer Organization and Design.",
        "[5] NASM Assembler Documentation and GCC/GDB Manuals.",
        "[6] scikit-learn Documentation for DecisionTreeClassifier."
    ]
    for ref in refs:
        add_body(doc, ref)

    out_docx = os.path.join(OUT_DIR, "COAL_Final_Report_Talha_Tariq.docx")
    doc.save(out_docx)
    print("Word report saved:", out_docx)
    return out_docx

if __name__ == "__main__":
    build_report()
