\# ScanPort 



An AI-powered MRZ passport scanner built for hotels and airports.

Automatically extracts passenger data from passport Machine Readable Zones using computer vision and OCR.



\## Features



\-  Live camera capture with real-time MRZ detection

\-  7-stage image processing pipeline (grayscale → CLAHE → gamma → deskew → enhance → adaptive → Otsu)

\-  Automatic data extraction (name, nationality, passport number, expiry date)

\-  Guest history with search and filtering

\-  Statistics dashboard

\-  Dark Glass UI theme (PyQt6)



\## Tech Stack



\- \*\*Python\*\* + \*\*PyQt6\*\* — desktop UI

\- \*\*OpenCV\*\* — image processing pipeline

\- \*\*PassportEye\*\* — MRZ detection and parsing

\- \*\*SQLite\*\* — local guest database



\## Project Structure

