"""Appraisal Vision v0.1 — user-verified inspection and documentation."""
import io
from PIL import Image, ImageOps
import streamlit as st
from joyra_core import Evidence, save_inspection, load_inspections, render_report

st.set_page_config(page_title="Appraisal Vision | JOYR ATECH", page_icon="🔍", layout="wide")
st.title("JOYR ATECH · Appraisal Vision")
st.caption("Local-first inspection prototype | No paid APIs | Human-verified findings")
st.info("An image alone cannot verify a component, fault, market value, or electrical safety.")
left, right = st.columns([3, 2])
with left:
    title = st.text_input("Device / inspection title", "Salvaged PCB inspection")
    mode = st.radio("Image source", ["Upload photograph", "Use camera"], horizontal=True)
    asset = st.file_uploader("PNG or JPG", type=["png", "jpg", "jpeg"]) if mode.startswith("Upload") else st.camera_input("Take a photo")
    if asset:
        try:
            img = ImageOps.exif_transpose(Image.open(io.BytesIO(asset.getvalue())))
            img.thumbnail((1600, 1200))
            st.image(img, caption="Uploaded image — no automatic component verification", use_container_width=True)
            st.caption(f"{img.width} × {img.height} pixels")
        except Exception as exc:
            st.error(f"Image could not be opened: {exc}")
            asset = None
with right:
    st.subheader("Evidence ledger")
    item = st.text_input("Item", "Component marking")
    details = st.text_area("Observation, measurement, or test result")
    status = st.selectbox("Evidence class", ["observed", "measured", "hypothesis", "verified", "unknown"])
    source = st.text_input("Evidence source", "visual inspection")
    if "findings" not in st.session_state:
        st.session_state.findings = []
    if st.button("Add finding"):
        try:
            st.session_state.findings.append(Evidence(item, details, status, source))
            st.success("Recorded")
        except ValueError as exc:
            st.error(str(exc))
    if st.button("Clear findings"):
        st.session_state.findings = []
    for i, e in enumerate(st.session_state.findings):
        st.write(f"{i + 1}. **{e.item}**: {e.details} ({e.status}; {e.source})")
notes = st.text_area("Engineering reasoning, uncertainties and next safe test")
if st.button("Save locally", type="primary"):
    try:
        result = save_inspection(title, st.session_state.findings, notes, asset.name if asset else "")
        st.session_state.report = render_report(result)
        st.success("Saved in local SQLite database")
    except ValueError as exc:
        st.error(str(exc))
if "report" in st.session_state:
    st.download_button("Download inspection report", st.session_state.report, "inspection.md", "text/markdown")
with st.expander("Saved inspections"):
    for record in load_inspections()[:20]:
        st.write(f"{record['created'][:10]} — {record['title']} ({record['id']})")
