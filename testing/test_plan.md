# PodText Version 1.0 Test Plan

## Project Information

**Project Name:** PodText

**Version:** 1.0

**Application Type:** Hybrid Text-to-Speech Web Application

**Testing Type:** Manual Functional Testing

---

# Testing Objectives

Verify that every feature of PodText works correctly, handles invalid input gracefully, and provides a consistent user experience.

---

# Test Environment

Operating System:
Windows 11

Browser:
Google Chrome

Backend:
Flask

Python Version:
3.x

---

# Test Modules

| Module | Status |
|---------|--------|
| Text Input | ⬜ |
| PDF Upload | ⬜ |
| DOCX Upload | ⬜ |
| TXT Upload | ⬜ |
| Translation | ⬜ |
| Online Engine | ⬜ |
| Offline Engine | ⬜ |
| Player | ⬜ |
| Playlist | ⬜ |
| Download | ⬜ |
| Error Handling | ⬜ |
| Responsive UI | ⬜ |

---

# Test Cases

## PT-001

Feature:
Simple Text Conversion

Input:
Hello World

Expected Result:

- Audio generated
- Player updates
- Download button displayed
- Success toast displayed

Actual Result:

(To be filled during testing)

Status:

PASS / FAIL

Remarks:

(To be filled)

---

## PT-002

Feature:
Empty Text

Input:

(empty)

Expected Result:

Display validation message.

No audio generated.

Status:

PASS / FAIL

---

## PT-003

Feature:
TXT Upload

Expected:

File read correctly.

Speech generated.

Status:

PASS / FAIL

---

## PT-004

Feature:
PDF Upload

Expected:

Text extracted.

Speech generated.

Status:

PASS / FAIL

---

## PT-005

Feature:
DOCX Upload

Expected:

Text extracted.

Speech generated.

Status:

PASS / FAIL

---