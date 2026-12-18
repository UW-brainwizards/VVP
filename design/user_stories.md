# VVP User Stories

## Who is the user?

* **Primary users:** Students and early-stage researchers interested in medical imaging, neuroscience, or machine learning who want to understand how MRI inputs are transformed into predicted brain stiffness maps.
* **Secondary users:** Instructors, clinicians, and science communicators who want a visual, no-install way to learn about or demonstrate the pipeline, and researchers who want to inspect example model performance without running the codebase themselves.

## What do they want to do with the tool?

Users want to learn how deep learning can predict brain tissue stiffness maps from MRI data. On the VVP website they can read the Background pages (MRI, MRE, deep learning, brain anatomy), pick a sample participant, scroll through brain slices, compare the predicted stiffness map with the measured MRE map, run the model on a preloaded sample with a Run prediction button, and read example performance results and limitations.

## What needs and desires do they want for the tool?

Users want an intuitive, educational website that makes the MRI-to-stiffness prediction process easier to understand. Key features include side-by-side comparisons of T1 MRI, measured MRE, and predicted stiffness on a shared color scale, a button that runs the model on built-in samples, clear sample information, example performance results, and plain-language explanations of MRI, MRE, and the model. They want no login, no coding, and no installation, and a layout that works on a phone. The tool should clearly communicate the model's limitations and should not present predictions as clinical diagnoses.

## What is their skill level?

Users range from beginners to advanced researchers. Some have little or no experience with programming, neuroscience, or medical imaging and need guided explanations. Others have intermediate Python, statistics, or data analysis skills but limited experience with MRI data or deep learning applications. Advanced users may already understand machine learning and want details on evaluation metrics and model versions. The site therefore combines beginner-friendly explanations with optional technical detail.

---

## Stories

1. **Melinda** is a graduate student with a mathematical background who has studied deep learning theoretically but has limited experience training models on real-world data. She wants to use the tool to understand the complete process of predicting brain stiffness maps from MRI, from the input scan to the model prediction and how it is evaluated. She values step-by-step explanations, clear visualizations, and a demonstration of how MRI inputs become stiffness maps, including running the model on a sample. She is comfortable with Python but has little experience working with MRI or MRE data. 

2. **Kate** is a graduate student studying machine learning who wants to explore how deep learning models can predict brain tissue stiffness maps from MRI data. She wants to view model predictions, compare predicted maps with measured MRE maps, and see how well the models perform using example results and metrics such as correlation, PSNR, and SSIM. She also wants information about the model architecture and the input processing steps. Her machine learning skills are advanced, but her neuroscience and MRI knowledge is limited. 

3. **Sofia** is a neuroscience student interested in understanding how artificial intelligence can be applied to brain imaging research. She wants to explore the relationship between MRI images and brain tissue stiffness maps and understand how a deep learning model generates its predictions. She would like side-by-side comparisons of the T1 MRI, the predicted stiffness map, and the measured MRE map, supported by explanations of the biological and imaging concepts. She has a good understanding of neuroscience and MRI but little programming or machine learning experience. 

4. **Jordan** is a data science student who wants to apply data analysis and visualization skills to a biomedical research problem. He wants to explore predictions across different sample participants, compare predicted and measured stiffness maps, and notice patterns in model errors using the example results. He would appreciate clear visual comparisons and, later, the ability to export figures for reports or presentations. He has a solid foundation in Python, statistics, and data visualization but is a beginner in medical imaging and neuroscience. 

5. **Priya** is a student who is curious about artificial intelligence and neuroscience but has little technical experience in either field. She wants to use the tool to see what brain stiffness maps look like and learn how a model can predict them from MRI images. She needs a simple interface, plain-language explanations, guided examples, and visual demonstrations that do not require her to write code or understand complex mathematical details. Her programming, deep learning, and MRI knowledge are all at a beginner level.

6. **Dr. Chen** is an instructor who teaches introductory courses related to machine learning, biomedical engineering, or neuroscience. She wants to use the tool as a teaching resource to demonstrate how deep learning can be applied to medical imaging. She values clear visualizations, intuitive explanations, sample data, and an easy-to-follow workflow that students can explore during class without installing software. She has a strong technical or academic background but may have varying levels of familiarity with the specific MRI-to-stiffness prediction task. 

7. **Daniel** is a research assistant working in a biomedical or computational research lab. He wants to understand an existing deep learning model that predicts brain stiffness maps from MRI data so that he can reproduce its results and potentially contribute to future experiments. He needs information about the datasets, model inputs and outputs, evaluation metrics, and known limitations. He would also value reproducible examples and downloadable visualizations for research discussions. He has intermediate Python skills and some neuroscience or research experience but is relatively new to this particular model and its workflow. 

8. **Johnny** is a master's student in the neuroscience department. He wants to learn more about the anatomy of the brain. His main needs are a way to visualize MRI and MRE data, helpful explanations of different anatomical structures, and to learn more about MRI and MRE. He has basic neuroscience knowledge but does not have access to real brain data. 

9. **Sandi** is a master's student in Mechanical Engineering. She wants a website that acts as a place for the information she needs for her brain biomechanics project, where she will be training a model to predict MRE stiffness maps from MRI data. She needs a central place to look at model performance, generate predictions, and read about MRI and MRE. She has coding and brain anatomy knowledge but is looking to dive deeper into machine learning and MR elastography. 

10. **Dr. Patel** is a biomedical imaging researcher evaluating whether the model is suitable for a new study. She wants to inspect predictions across multiple sample subjects, spot cases where the model performs poorly, and understand whether errors relate to specific tissue regions. She needs transparent performance summaries, consistent visualizations, and clear documentation of the model's training data and limitations. She has advanced experience with MRI research and statistics but wants an efficient interface for reviewing model behavior without rebuilding the analysis pipeline. 

11. **Alex** is a computer science student working on a group project involving medical imaging. He wants to understand how the existing prediction model connects to the website so he can help develop new features. He needs sample inputs and outputs and a simple way to test whether the Run prediction button works. He is comfortable with Python and web development but has limited experience with medical imaging. 

12. **Maya** is a biomedical engineering student who wants to explore how different MRI preprocessing steps affect the images used for prediction. She wants to view the images before and after preprocessing, including skull stripping and normalization. She needs a way to switch between processing stages and understand what changes were made. She has experience with MATLAB and basic image processing but is new to deep learning. 

13. **Ethan** is a research student working with MRI datasets collected from different studies. He wants to check whether images are properly formatted and ready to be used by the prediction tool. He needs information about image dimensions, resolution, missing files, and any issues that might prevent a prediction. He is familiar with Python and data cleaning but has limited experience with MRI file formats. 

14. **Sarah** is a medical student interested in understanding the relationship between MRI and MRE data. She wants to explore how the two modalities complement each other in providing information about brain tissue properties. She needs a way to compare and contrast the data from both sources, along with explanations of the underlying physics and biological significance. She has basic knowledge of medical imaging but is new to the field of MR elastography. 

15. **Noah** is a graduate student working with a research team that regularly discusses brain imaging results. He wants to save interesting examples and share them with teammates before meetings. He needs a way to bookmark specific samples, add short notes, and share links that open the same visualization. He has basic Python and data analysis skills but prefers a simple interface for collaboration. 

16. **Grace** is a student with color vision deficiency who is interested in exploring medical imaging visualizations. She wants to understand differences in predicted stiffness values without relying entirely on color. She needs accessible color palettes, clear numerical labels, and adjustable visualization settings. She has basic knowledge of data visualization and little experience with MRI. 

17. **Leo** is a machine learning student interested in comparing results from different versions of an existing prediction model. He wants to see how the same MRI sample is predicted by each version and keep track of which model produced each result. He needs side-by-side visualizations, model version labels, and a summary of the differences. He understands Python and machine learning but is unfamiliar with brain biomechanics. 

18. **Mike** is a software developer helping maintain a research visualization website. He wants to make sure the application continues working when new samples or prediction results are added. He needs clear error messages, data validation checks, and automated tests for the main features. He has experience with Python, GitHub, and software testing but little knowledge of neuroscience. 

19. **Charlie** is a second-year medical student interested in neurosurgery, and he is still learning about brain anatomy and stroke detection. He wants to learn more about brain anatomy and how it changes in the presence of disease and aging. Charlie has no coding experience but has a basic understanding of neuroscience.

20. **Shanae** is a mechanical engineering student who wants to build medical devices after she graduates. She is particularly interested in the machines used to generate MRE stiffness maps. She wants a website where she can learn more about MRE and view different stiffness maps. She has solid mechanical engineering knowledge but limited brain anatomy knowledge. 

21. **Dave** is a professor in neurology who is teaching a neurological diseases course. The students are currently learning how neurological diseases can alter the brain. Dave wants an interactive website where the students can look at MRE stiffness maps and observe changes in brain stiffness in the presence of disease. Dave is an expert in brain anatomy, neurology, and neuroscience. 

22. **Anika** is a graduate student in biomedical engineering who is interested in the application of deep learning to medical imaging. She wants to understand how different neural network architectures affect the prediction of brain stiffness maps from MRI data. She needs a way to understand the model design, compare performance across model versions, and see how changes influence predictions. She has experience with Python and basic machine learning concepts but is new to deep learning applications in medical imaging.

23. **Lena** is a physical therapist who works with patients recovering from neurological conditions. She wants to understand how brain stiffness changes relate to functional outcomes she observes clinically. She needs plain-language explanations connecting stiffness maps to patient symptoms, without requiring any coding or machine learning knowledge. She has strong clinical knowledge but no technical background in imaging or AI. 

24. **Marcus** is an undergraduate student doing a literature review on MR elastography for a neuroscience seminar. He wants to understand what MRE stiffness maps look like, how they are generated, and how AI is being applied to predict them. He needs clear explanations, labeled examples, and citable context about the technology. He has basic biology knowledge but no imaging or programming experience.

25. **Yuki** is a data engineer responsible for maintaining the research lab's data pipeline. She wants to verify that new batches of MRI data are compatible with the prediction tool before they are processed. She needs data validation summaries, file format checks, and clear error reporting. She has strong Python and data engineering skills but limited neuroscience knowledge. 

26. **Fatima** is a science communicator writing an article about AI in medicine for a general audience. She wants to explore the tool to understand how deep learning predicts brain stiffness maps so she can explain it accessibly to non-experts. She needs intuitive visualizations, plain-language explanations, and concrete examples she can reference in her writing. She has no coding or neuroscience background. 

27. **Raj** is a machine learning engineer at a healthcare startup evaluating research tools for potential integration into a clinical workflow. He wants to assess the model's architecture, understand its inputs and outputs, and test it by running predictions. He needs technical documentation, sample inputs and outputs, and performance benchmarks. He has strong software and ML engineering skills but limited clinical imaging experience. 

28. **Isabelle** is a high school student participating in a university outreach program about AI in medicine. She wants to explore what brain scans look like and understand in simple terms how a computer can learn to predict brain properties from images. She needs a fully guided experience with no code, visual storytelling, and age-appropriate explanations. She has no background in neuroscience, imaging, or programming. 

29. **Dr. Osei** is a neurologist collaborating with the research team on a study involving patients with neurodegenerative disease. He wants to view predicted stiffness maps for sample participants and judge whether predictions look anatomically plausible. He needs subject-level browsing and, later, the ability to annotate or flag cases and download summaries. He has deep clinical and neuroanatomy expertise but prefers not to interact with code. 

30. **Carmen** is a science museum exhibit designer creating an interactive display about brain imaging technology. She wants to use the tool as inspiration and reference for how MRI and MRE data can be visualized in an engaging, public-facing way. She needs visually striking comparisons, simple labels, and an understanding of what aspects of the data are most intuitive to non-scientists. She has strong design skills and general science literacy but no technical imaging or ML background. 

31. **Maya (undergraduate)** is a bioengineering undergraduate who opens the site from a class link. She has no brain scans of her own and no imaging software. She wants to pick a sample participant, scroll through the brain slices, and see the T1 MRI next to the measured MRE stiffness map. She needs plain-language labels and a phone-friendly layout. She knows basic biology but has not seen NIfTI files, voxels, or elastograms. 

32. **Jonas** is a master's student in data science who wants to see the deep learning model actually run rather than only read about it. He wants to choose a preloaded sample, click a button to run the model, and see the new predicted stiffness map next to the T1 MRI and the measured MRE. He needs visible progress, a clear label for live versus precomputed results, and a fallback if the model is unavailable. He knows machine learning basics but has little MRI or MRE background. 

33. **Dr. Okafor** is a neuroimaging researcher curious whether deep learning can stand in for MRE. She wants to compare the predicted and measured maps on the same slice and be confident they share one color scale. She needs clear panel labels, units on the colorbar, and honest notes on where the model is smoother or less accurate. She is highly skilled in MRI and MRE and moderately skilled in deep learning. 

34. **Dr. Lee** is a clinician-scientist who is skeptical of AI results and wants evidence of how well the model works and where it fails. He wants to read example results, understand the metrics in plain language, and see the limitations next to the results. He needs an honest, non-promotional presentation and a visible research-only notice. He knows clinical neuroscience well but not deep learning metrics. 

35. **Mr. Alvarez** is a high school science teacher who wants a free, no-login explanation of MRI, MRE, and deep learning that students can read on laptops or phones. He needs short, well-labeled pages with defined terms, images with captions, and an easy way to move from the background material to the sample visualization. He has general science knowledge but no MRI physics background.

---

## How the stories map to use cases

| Use case | Representative stories |
|---|---|
| UC1: View MRI and MRE brain slices | 3, 5, 8, 14, 19, 20, 24, 28, 30, 31, 35 |
| UC2: Run the model and view a prediction | 1, 2, 4, 6, 7, 9, 11, 27, 32 |
| UC3: Compare predicted vs measured maps | 1, 2, 3, 4, 10, 16, 17, 29, 33 |
| UC4: Understand model performance and limitations | 2, 7, 10, 17, 22, 27, 34 |
| UC5: Explore educational content | 5, 6, 8, 14, 20, 23, 24, 26, 28, 30, 35 |
| Future work | 12, 13, 15, 25 |
