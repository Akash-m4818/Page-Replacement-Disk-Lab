<<<<<<< HEAD
# Page & Disk Lab
**Interactive Page Replacement and Disk Scheduling Simulator**

Team members: **S S Tarun** and **Akash M**

## Project overview
Page & Disk Lab is an educational Operating Systems project that demonstrates six algorithms in one interactive application.

### Page replacement
- **FIFO:** Replaces the page that entered memory earliest.
- **LRU:** Replaces the page that has not been used for the longest time.
- **Optimal:** Replaces the page whose next use is farthest in the future. It is a theoretical benchmark.

### Disk scheduling
- **FCFS:** Processes requests in arrival order.
- **SSTF:** Selects the pending request closest to the current head.
- **SCAN:** Moves in one direction, then reverses at the disk boundary.

## Features
- Editable page reference string and frame count.
- Step-by-step page trace with HIT / FAULT.
- Page-hit, page-fault and hit-rate calculations.
- Editable disk request queue, initial head, disk size and SCAN direction.
- Disk-head route and total movement calculation.
- Comparison charts and input validation.

## Technology
- Python — algorithm logic.
- Streamlit — interactive web interface.
- Pandas — result tables and chart data.

## Files
```text
Page_Disk_Lab/
├── app.py
├── algorithms.py
├── requirements.txt
├── README.md
└── tests/
    └── test_algorithms.py
```

## Run on Windows
1. Install Python 3.10 or newer.
2. Extract or clone this repository.
3. Open the folder in VS Code and open Terminal.
4. Create a virtual environment:
   `python -m venv .venv`
5. Activate it:
   `.venv\\Scripts\\activate`
6. Install packages:
   `pip install -r requirements.txt`
7. Start the app:
   `streamlit run app.py`
8. Open the local URL shown in the terminal (normally http://localhost:8501).

## Sample inputs
Page reference string: `7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2`  
Frames: `3`

Disk queue: `98, 183, 37, 122, 14, 124, 65, 67`  
Initial head: `53`  
Disk size: `200`  
SCAN direction: `Right`

## Run tests
`python -m unittest discover -s tests -v`

## Scope and limitations
This is an educational simulation, not a real operating-system memory manager or disk driver. The SCAN implementation travels to the selected disk boundary before reversing. Head movement is measured in cylinder-distance units and is not a full real-world disk latency model.
=======
# Page-Replacement-Disk-Lab
Interactive Page Replacement and Disk Scheduling Simulator
>>>>>>> ffcdf78d1faf4df3d892f19b53e4418f7fdd3939
