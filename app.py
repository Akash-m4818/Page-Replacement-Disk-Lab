import streamlit as st
import pandas as pd
from algorithms import page_replacement, disk_scheduling

st.set_page_config(page_title="Page & Disk Lab", page_icon="🧠", layout="wide")
st.title("🧠 Page & Disk Lab")
st.caption("Interactive Operating Systems simulator | S S Tarun & Akash M")

with st.sidebar:
    st.header("Project controls")
    module = st.radio("Choose module", ["Page Replacement", "Disk Scheduling"])
    st.divider()
    st.write("Team members")
    st.write("S S Tarun")
    st.write("Akash M")
    st.caption("Educational simulation; it does not control physical RAM or disks.")

if module == "Page Replacement":
    st.header("1. Page Replacement")
    st.write("Compare FIFO, LRU and Optimal using the same reference string.")
    raw = st.text_input("Page reference string", "7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2")
    frames = st.slider("Number of memory frames", 1, 6, 3)
    try:
        refs = [int(x.strip()) for x in raw.split(",") if x.strip()]
        if not refs: raise ValueError("Enter at least one page.")
        results = {}
        cols = st.columns(3)
        for col, alg in zip(cols, ["FIFO", "LRU", "OPTIMAL"]):
            hist, hits, faults = page_replacement(refs, frames, alg)
            results[alg] = (hist, hits, faults)
            with col:
                st.subheader(alg)
                st.metric("Page faults", faults)
                st.metric("Page hits", hits)
                st.metric("Hit rate", f"{hits/len(refs)*100:.1f}%")
        chosen = st.selectbox("Detailed trace", ["FIFO", "LRU", "OPTIMAL"])
        hist = results[chosen][0]
        trace = [{"Step": r["Step"], "Page": r["Page"], "Result": r["Result"],
                  "Frames": " | ".join(map(str, r["Frames"]))} for r in hist]
        st.dataframe(pd.DataFrame(trace), use_container_width=True, hide_index=True)
        chart = pd.DataFrame({"Algorithm": list(results.keys()),
                              "Page faults": [results[a][2] for a in results]})
        st.subheader("Page-fault comparison")
        st.bar_chart(chart, x="Algorithm", y="Page faults")
        best = min(results, key=lambda a: results[a][2])
        st.success(f"{best} has the fewest page faults for this input: {results[best][2]}.")
        st.info("HIT = page already in memory. FAULT = page must be loaded.")
    except ValueError as e:
        st.error(f"Input error: {e}. Use comma-separated whole numbers.")

else:
    st.header("2. Disk Scheduling")
    st.write("Compare FCFS, SSTF and SCAN using the same request queue.")
    raw = st.text_input("Disk request queue", "98, 183, 37, 122, 14, 124, 65, 67")
    c1, c2, c3 = st.columns(3)
    with c1: head = st.number_input("Initial head", min_value=0, max_value=499, value=53)
    with c2: size = st.number_input("Disk size (cylinders)", min_value=50, max_value=500, value=200)
    with c3: direction = st.selectbox("SCAN direction", ["Right", "Left"])
    try:
        requests = [int(x.strip()) for x in raw.split(",") if x.strip()]
        results = {}
        for alg in ["FCFS", "SSTF", "SCAN"]:
            order, path, movement = disk_scheduling(requests, int(head), alg, int(size), direction)
            results[alg] = (order, path, movement)
        cols = st.columns(3)
        for col, alg in zip(cols, results):
            with col:
                st.subheader(alg)
                st.metric("Head movement", f"{results[alg][2]} cylinders")
        chosen = st.selectbox("Detailed route", ["FCFS", "SSTF", "SCAN"])
        order, path, movement = results[chosen]
        st.write("Head route: " + " → ".join(map(str, path)))
        route = pd.DataFrame({"Step": range(len(path)), "Cylinder": path})
        st.line_chart(route, x="Step", y="Cylinder")
        chart = pd.DataFrame({"Algorithm": list(results.keys()),
                              "Head movement": [results[a][2] for a in results]})
        st.subheader("Head-movement comparison")
        st.bar_chart(chart, x="Algorithm", y="Head movement")
        best = min(results, key=lambda a: results[a][2])
        st.success(f"{best} has the lowest head movement for this input: {results[best][2]} cylinders.")
        st.info("Head movement is the total distance between consecutive cylinder positions.")
    except ValueError as e:
        st.error(f"Input error: {e}. Check your cylinder values and disk size.")

st.divider()
st.caption("Python • Streamlit • Pandas | Page & Disk Lab")
