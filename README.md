# From Weeds to Wealth 🌿

A bilingual (English + Punjabi) Streamlit research portal for the project.

## Features
- Premium botanical/scientific visual theme
- English and Punjabi navigation labels
- Searchable weed research catalogue
- Eight innovation/product concept pages
- Process steps, science explanations and safety notes
- Environmental and rural impact section
- Original PDF download area

## Run locally
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Push this folder to a GitHub repository.
2. Go to https://share.streamlit.io/
3. Sign in with GitHub and choose **Create app**.
4. Select this repository, branch `main`, and entrypoint `app.py`.
5. Deploy.

## Add the original PDFs
Place the two source PDFs in `assets/research/` with these exact filenames:
- `Write up.pdf`
- `weeds research.pdf`

## Important content note
The weed-use descriptions are traditional-use statements transcribed/organised from the supplied research document. They are not clinical evidence or medical advice. Review botanical identifications, safety notes, source citations and all Punjabi text with the project team before public release.

## Recommended before exhibition
- Add institution logo and team details.
- Replace any generic visuals with photographs of your own specimens and prototypes.
- Verify every botanical identification and local name.
- Add full bibliography and image credits.
