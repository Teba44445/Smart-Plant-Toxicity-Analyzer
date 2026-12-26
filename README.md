# Smart Plant Toxicity Analyzer

An educational web application based on the supplied Smart Plant Toxicity Analyzer project.
It uses Python and Streamlit to let visitors search six plants and view the information stored
in the project's plant data module.

## Project contents

- `app.py` — Streamlit web interface.
- `plant_code.py` — plant information and the `search_plant_name()` search function.
- `requirements.txt` — Python dependency list.

## Run on your computer

1. Install Python 3.10 or newer.
2. Open a terminal inside this folder.
3. Install the dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   streamlit run app.py
   ```

5. Open the local address printed by Streamlit in your browser.

## Publish online with Streamlit Community Cloud

1. Upload the contents of this folder to a GitHub repository.
2. Sign in to Streamlit Community Cloud using the GitHub account that owns the repository.
3. Create a new app and select the repository and branch.
4. Set the main file path to `app.py`.
5. Deploy. The cloud service installs the packages listed in `requirements.txt`.

## Search terms

The current data module includes:
- Nerium oleander
- Castor Bean
- Colocynth
- Datura
- Mint
- Myrtus communis

## Important limitations

- The application displays the information supplied in the project's data file; it does not independently verify botanical or medical claims.
- Search currently supports the plant names/English keywords implemented in `plant_code.py`.
- This is an educational project, not a medical diagnostic or emergency-response tool.
- The web app is a Streamlit adaptation of the desktop project; it does not run the original PyQt5 window inside the browser.
