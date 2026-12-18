# VVP Use Cases

Virtual Virtual Palpation (a.k.a. VVP), presented by the UW Brain Wizards, is a Streamlit website that teaches how deep learning can predict brain stiffness maps (MRE) from MRI! This file lists the use cases the current site supports. Each use case has a matching GitHub issue that holds the detailed responsibilities and checks.

## Current product at a glance

*   **Home page:** title, short intro, image, a "Background" button with a table of contents, and a "Visualize how the VVP works!" button.
*   **Background pages:** MRI, MRE, Deep learning (with example results at 50 Hz), and Brain anatomy. Each page has "Back to home".
*   **Visualize page:** pick a sample participant, see sample information (age, sex, 50 Hz MRE), scroll axial slices, and view T1 MRI, measured MRE (ground truth), and predicted stiffness side by side with a shared color scale and a labeled colorbar.
*   **Run prediction button:** runs the model on a preloaded sample (T1 MRI + ADC map) and shows the new predicted stiffness map. A precomputed prediction is always available.
---

# USE CASE 1: VIEW MRI AND MRE BRAIN SLICES FOR A SAMPLE PARTICIPANT

### Who is the User?
* **Persona/Role:**
Maya (Undergraduate bioengineering student)
Johnny (Neuroscience MS student)
Sofia (Neuroscience student)
Charlie (Medical student)
Sarah (Medical student)
Shanae (ME student)
Marcus (Undergrad)
Isabelle (High school student)

* **Context:** Users with little to no coding experience who want to look at real brain imaging data without owning a scan or any imaging software.

### What Do They Want to Do with the Tool?
* **Primary Tasks:**
  * Choose a sample participant
  * Scroll through axial slices of the brain
  * See the T1 MRI next to the measured MRE stiffness map
* **Operational Workflows:**
  * *Standard Operations:*
    1. User clicks "Visualize how the VVP works!" -> System opens the Visualize page with a Participant dropdown.
    2. User picks a participant -> System shows sample information (age, sex, 50 Hz) and loads the T1, measured MRE, and predicted volumes.
    3. User moves the "Axial slice" slider (starts at the middle slice) -> System updates all panels and shows "Slice X of N".
    4. User reads the panel titles and colorbar -> System shows T1 MRI, Ground Truth (Measured MRE), and Prediction with "Stiffness (Pa)".
    5. User clicks "Back to home" -> System returns to the home page.
  * *Edge/Exception Operations:*
    * Edge: the volume has only one slice -> hide or disable the slider and show that slice without crashing.
    * Edge: a slice has little or no brain data -> show the image with a note that the slice has little or no data.
    * Exception: the sample manifest is missing or unreadable -> show "Could not open the sample manifest" with the reason.
    * Exception: the manifest is empty -> show "No samples are listed in the manifest."
    * Exception: a scan file is missing, corrupted, or the volumes have mismatched shapes -> show "Could not load sample images" with the reason.
    * Exception: a slice has no valid stiffness values -> show "No valid stiffness values found in this slice." and keep the slider usable.

### What Are the Inputs and Outputs?
* **Inputs:** Selected sample participant (from the built-in manifest) and a slice number
* **Outputs:** T1, measured MRE, and predicted stiffness images for that slice, with sample information, panel labels, and a labeled colorbar

### What Are Their Needs and Desires?
* Built-in sample data, no upload, login, or file-format knowledge
* Plain-language labels and sample information
* T1, measured MRE, and prediction always on the same slice
* Colorblind-safe colormap (viridis) with units on the colorbar
* Readable on a phone
* Every error says what went wrong and what to do next

### What is Their Skill Level?
* Beginner to intermediate; little or no programming, imaging, or ML experience

### Implied Use Cases
* The tool must read NIfTI files in the background. Most users will never think about file formats, but nothing works without this.
* A sample dataset must always be available so users without their own data can still explore.

---

# USE CASE 2: RUN THE MODEL AND VIEW A STIFFNESS PREDICTION

### Who is the User?
* **Persona/Role:**
Jonas (Data science master's student)
Sandi (ME MS student)
Kate (ML grad student)
Melinda (Math grad student)
Jordan (Data science student)
Daniel (Research assistant)
Alex (CS student)
Raj (ML engineer)

* **Context:** Users with some technical background who want to see the deep learning model actually run on an MRI input and produce a stiffness map, without installing anything or having their own scans.

### What Do They Want to Do with the Tool?
* **Primary Tasks:**
  * Choose a preloaded sample (T1 MRI + ADC map)
  * Click a button that runs the model
  * View the new predicted stiffness map next to the T1 MRI and the measured MRE
* **Operational Workflows:**
  * *Standard Operations:*
    1. User opens the Visualize page and picks a participant -> System shows sample information and the precomputed prediction labeled "Precomputed".
    2. User clicks "Run prediction" -> System starts the model on that sample's T1 + ADC and shows progress with a short step-by-step explanation.
    3. Model finishes -> System shows the new map next to T1 and measured MRE, labeled "Live prediction", on a shared color scale.
    4. User reads the notice -> System shows "Research prototype. Not for diagnosis or clinical decisions."
  * *Edge/Exception Operations:*
    * Edge: the run takes a long time on CPU -> keep showing progress and say it may take a few minutes.
    * Edge: the user clicks "Run prediction" again for the same sample -> reuse the finished result or ask before re-running; never mix two results.
    * Edge: the user changes participant during a run -> cancel or ignore the old run and show only the new participant.
    * Exception: the model, its weights, or the compute server is unavailable, or the run times out -> show "The model is temporarily unavailable," offer Retry, and keep the precomputed prediction visible.
    * Exception: a model input (for example the ADC map) is missing -> say which input is missing and disable the button for that sample.
    * Exception: the output has the wrong shape or contains NaNs -> do not display it, show a specific error, and fall back to the precomputed prediction.
    * Exception: the user leaves the page during a run -> state that the run stops and the result is not saved.

### What Are the Inputs and Outputs?
* **Inputs:** A preloaded sample (T1 MRI + ADC map)
* **Outputs:** Predicted MRE stiffness map shown as a heatmap next to the T1 and measured MRE, labeled "Live" or "Precomputed"

### What Are Their Needs and Desires?
* Fast, reliable prediction with visible progress
* A precomputed fallback so the page always works
* Clear visual output with a labeled color scale
* Step-by-step explanation of what the model is doing
* Information about model limitations and what predictions should not be used for

### What is Their Skill Level?
* Intermediate to advanced; comfortable with Python and data analysis, varying ML and MRI experience

### Implied Use Cases
* The tool must handle prediction failures gracefully with clear error messages. This is essential and easily overlooked.
* The tool must validate model output (shape, NaNs) before drawing it.
* The tool must clearly communicate that predictions are not clinical diagnoses.

---

# USE CASE 3: COMPARE PREDICTED VS MEASURED STIFFNESS MAPS

### Who is the User?
* **Persona/Role:**
Dr. Okafor (Neuroimaging researcher)
Kate (ML grad student)
Jordan (Data science student)
Leo (ML student)
Dr. Patel (Biomedical imaging researcher)
Dr. Osei (Neurologist)
Melinda (Math grad student)
Sofia (Neuroscience student)
Grace (Student with color vision deficiency)

* **Context:** Users who want to judge how closely the model's predictions match the ground truth MRE maps.

### What Do They Want to Do with the Tool?
* **Primary Tasks:**
  * Display measured and predicted maps side by side for the same slice
  * Be sure both maps use the same color scale
  * Notice where the prediction is smoother, softer, or stiffer than the measurement
* **Operational Workflows:**
  * *Standard Operations:*
    1. User picks a participant -> System loads the measured and predicted maps.
    2. System shows "Ground Truth (Measured MRE)" and "Prediction" with one shared color range and a labeled colorbar.
    3. User moves the slice slider -> System updates both maps together.
    4. User reads the Deep learning notes on interpreting differences -> System explains smoothing and the difficulty at extreme stiffness values.
  * *Edge/Exception Operations:*
    * Edge: the two maps are nearly identical on a slice -> show both normally with no error.
    * Edge: the measured map has masked or missing areas -> show them as background and keep them out of the color range.
    * Exception: the two volumes have different shapes -> do not show them as a pair and explain why.
    * Exception: a slice has no valid values -> show "No valid stiffness values found in this slice."
    * Exception: a participant has no measured MRE -> say that comparison needs a measured map and offer other samples.

### What Are the Inputs and Outputs?
* **Inputs:** Predicted stiffness map + measured MRE map for the same participant and slice
* **Outputs:** Side-by-side visualization on a shared color scale with clear panel labels

### What Are Their Needs and Desires?
* Identical min/max on both maps so the comparison is meaningful
* Clear labels that say which map is predicted and which is measured
* Colorblind-safe colormap with numbers on the colorbar
* Honest framing that the model cannot fully replace MRE

### What is Their Skill Level?
* Intermediate to advanced; comfortable with data visualization and ML metrics

### Implied Use Cases
* A consistent color scale across both maps is implied but critical. Without it the comparison is misleading.
* The tool must clearly label which map is predicted and which is measured.

---

# USE CASE 4: UNDERSTAND MODEL PERFORMANCE AND LIMITATIONS

### Who is the User?
* **Persona/Role:**
Dr. Lee (Clinician-scientist)
Kate (ML grad student)
Dr. Patel (Biomedical imaging researcher)
Jordan (Data science student)
Raj (ML engineer)
Daniel (Research assistant)
Leo (ML student)
Anika (Biomedical engineering grad student)

* **Context:** Users who want evidence of how well the model works and where it fails before trusting it.

### What Do They Want to Do with the Tool?
* **Primary Tasks:**
  * Read example results from the trained models
  * Understand the metrics (voxelwise correlation, PSNR, SSIM)
  * Learn the known limitations
* **Operational Workflows:**
  * *Standard Operations:*
    1. User opens Background > Deep learning -> System explains the question, the U-Net idea, and "Key ideas in our models" (SPADE, FiLM, PSNR, SSIM).
    2. User views "Example results at 50 Hz" -> System shows measured MRE, Legacy U-Net and ResEncL predictions, and error maps for six example subjects, with a "Reading the figure" explanation.
    3. User reads the limitations -> System states that predictions are smoother and very high or low stiffness is harder to predict.
    4. User sees the research-only notice -> System displays "Research prototype. Not for diagnosis or clinical decisions."
  * *Edge/Exception Operations:*
    * Edge: the user leaves the "Key ideas" expander closed -> the main text still stands on its own.
    * Exception: the results figure is missing -> show "Image not found: images/<filename>" and keep the text readable.
    * Exception: numbers in the text no longer match the figure -> fix before release (human review step).

### What Are the Inputs and Outputs?
* **Inputs:** None (static content)
* **Outputs:** Results figure with reading guide, metric definitions, limitations, and the research-only notice

### What Are Their Needs and Desires?
* Transparent, honest summaries of performance, not promotional
* Plain-language definitions of each metric, with technical detail optional
* Limitations shown next to the results
* Ability to compare model versions (Legacy U-Net vs ResEncL) in the example figure

### What is Their Skill Level?
* Intermediate to advanced; varying familiarity with deep learning metrics

### Implied Use Cases
* The research-only notice must appear wherever predictions or results are shown.
* Numbers in the text must stay consistent with the figure.

---

# USE CASE 5: EXPLORE EDUCATIONAL CONTENT ABOUT MRI, MRE, AND DEEP LEARNING

### Who is the User?
* **Persona/Role:**
Mr. Alvarez (High school science teacher)
Dr. Chen (Instructor)
Priya (Curious student)
Isabelle (High school student)
Fatima (Science communicator)
Carmen (Museum exhibit designer)
Lena (Physical therapist)
Sarah (Medical student)
Charlie (Medical student)
Shanae (ME student)
Marcus (Undergrad)
Dave (Neurology professor)

* **Context:** Users with no or limited technical background who want to understand the biological, physical, and technical ideas behind brain stiffness mapping and AI prediction.

### What Do They Want to Do with the Tool?
* **Primary Tasks:**
  * Learn what MRI, MRE, and brain stiffness are
  * Understand how deep learning is applied to predict stiffness
  * Review basic brain anatomy
  * Move on to the visualization when ready
* **Operational Workflows:**
  * *Standard Operations:*
    1. User opens the home page -> System shows the title, intro, image, a "Background" button with a table of contents, and a "Visualize how the VVP works!" button.
    2. User clicks "Background" or a section name (MRI, MRE, Deep learning, Brain anatomy) -> System opens the Background page on that section.
    3. User switches sections with "Choose a section" -> System shows that section's text, tables, and labeled images.
    4. User finishes reading -> System offers "Back to home" at the top and bottom, from which the user can open the visualization.
  * *Edge/Exception Operations:*
    * Edge: the user refreshes the browser -> the site returns to the home page (navigation is not saved in the URL).
    * Edge: slow connection -> text appears first and images may load later.
    * Exception: an image file is missing -> show "Image not found: images/<filename>" and keep the page usable.
    * Exception: small phone screen -> reflow the layout and keep tables and images readable without sideways scrolling.

### What Are the Inputs and Outputs?
* **Inputs:** None (static educational content)
* **Outputs:** Educational pages with text, tables, labeled images, and captions

### What Are Their Needs and Desires?
* Plain-language explanations with no assumed technical knowledge and defined terms
* Visual demonstrations that work without code
* Easy navigation between sections and back to home
* Limitations stated honestly (MRE is expensive, slow, and not widely available)
* Context on why brain stiffness matters scientifically

### What is Their Skill Level?
* Beginner; little or no programming, neuroscience, or ML experience

### Implied Use Cases
* This content must be fully accessible without login or technical setup.
* The educational section must load quickly and work on mobile devices.
