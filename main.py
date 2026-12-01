import streamlit as st
import pandas as pd

REQUIRED_COLS = ["flow_cell_id","sample_id","experiment_id","kit"]
SAMPLE_RANGE = range(1,25)

st.markdown("# FL16S Samplesheet prep")
st.markdown(
                """
                <style>
                [data-testid="stElementToolbar"] {
                    display: none;
                }
                </style>
                """,
                unsafe_allow_html=True
            )
samplesheet_original = st.file_uploader("Upload the samplesheet csv from the minion machine")

if samplesheet_original:

    st.info("You can copy-paste multiple cells (excell style); but might need to give permision for the application to access your clipboard.",icon="💡")
    info = pd.read_csv(samplesheet_original)
    missing_cols = [c for c in REQUIRED_COLS if not c in info.columns]

    if len(missing_cols) > 0:
        st.error(f"Samplesheet is missing {missing_cols} column(s).", icon="🚨")
    else:
        info = info[REQUIRED_COLS]
        info["kit"] = "SQK-16S114-24"
        info = pd.concat([info for i in SAMPLE_RANGE])
        info["alias"] = ""
        info["barcode"] = ["barcode" + str(i).zfill(2) for i in SAMPLE_RANGE]
        disabled_cols = ["barcode"]
        disabled_cols.extend(REQUIRED_COLS)
        display_order = ["alias"]
        display_order.extend(disabled_cols)
        edited_info = st.data_editor(
            info[display_order],
            column_config={
            "alias": "What is the sample name with this barcode?"
            },
            disabled = disabled_cols,
            hide_index = True
        )

        csv = edited_info.to_csv(index=False).encode("utf-8")
        with st.sidebar:
            st.write("Finish the samplename definitions on the right and download the result using this button:")
            st.download_button(
              label="Download Sample Sheet",
              data=csv,
              file_name="samplesheet.csv",
              mime="text/csv"
            )

