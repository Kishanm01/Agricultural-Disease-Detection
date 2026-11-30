# Agricultural-Disease-Detection

# Abstract
Deep Neural Network (DNN) training is a powerful tool in Machine Learning (ML) as proven in many industries such as Healthcare, Finance, and Manufacturing, etc. With Artificial Intelligence (AI) applications in early detection of Alzheimer's and automated marketing analytics and credit risk assessments in Healthcare and Finance sectors, respectively, it has been driving force behind both scientific discovery and industrial automation. However, Agriculture industry is not trailing behind greatly as it has also shown advancement of using ML to alleviate problems in pre-harvesting, harvesting and post-harvesting.

Tomato leaf disease detection helps identifying various infections that impact tomato plants. Before recent technological advancements, farmers had to manually visual inspect each plant for certain discoloration or lesions. These traditional ways are often slow, time-consuming, and labor intensive. They rely on personal experience and often led to detecting disease only after it has caused significant damage. Early and accurate detection of these diseases can help farmers take actions in time to protect their plants from the damages.

Training DNN is also costly due to its high computation cost and lack of large dataset, especially for uses in academia. Companies spends high financial and time costs to collect and train large dataset Most recent ML problems comes from data. There are not enough data to the specific problems the company is trying to solve. To mitigate these problems, numerous learning methods were found in the academic that have demonstrated high performance using small dataset.
Shot-based learning methods are recent innovation for training models with few and limited to no training data. In cases where large datasets are very few and limited, this method utilizes transfer learning from pre-trained models, trained with different datasets, and uses its weights to fit your model.

  • Zero Shot Learning: Methods relying on existing pre-trained model without any specific training data.
  
  • Few Shot Learning: Methods relying on few training data to allow some context to be trained and understand the desired patterns.
  
This project compares the performance of different learning methods using ML models, from traditional machine learning techniques (SVM and KNN) to pre-trained CNN models (VGG16). By analyzing models performance, I explore the potential implications of solving tasks with small dataset.

# Authors
Kishan Mistry

# Citation
[1] M. Chebrolu, K. Garikapati, Y. Veeramachaneni, J. Annabathina, S. K. Mishra and S. K. Mishra, "Tomato Leaf Disease Detection Using Deep Learning and Machine Learning," 2025 International Conference on Artificial Intelligence and Machine Vision (AIMV), Gandhinagar, India, 2025, pp. 1-5, doi: 10.1109/AIMV66517.2025.11203422. Available: https://ieeexplore.ieee.org/document/11203422

[2] Kadir Ertas, Muhammed Yildirim “Digital Transformation in Agriculture, Detection of Diseases on Tomato Leaves with Artificial Intelligence ” Malatya Turgut Ozal University Journal of Engineering and Natural Sciences, 2024.

[3] R. Sathya ; S Senthilvadivu, S. Ananthi ; V.C. Bharathi ; G Revathy “Vision Based Plant Leaf Disease Detection and Recognition Model Using Machine Learning Techniques ” In 2024, IEEE.

[4] K. S. Jang, “Learning Method Comparison for Small Dataset” 2021 Stanford University. Available: https://cs230.stanford.edu/projects_fall_2021/reports/102913899.pdf.

[5] Jake Snell, Kevin Swersky, and Richard Zemel (2017) Prototypical networks for few-shot learning. In Proceedings of the 31st Annual Conference on Neural Information Processing Systems (NeurIPS). Available: https://papers.nips.cc/paper_files/paper/2017/file/cb8da676 7461f2812ae4290eac7cbc42-Paper.pdf

[6] https://keras.io/api/layers/normalization_layers/batch_normalization/

[7] Kaggle Tomato Leaf Disease Images Dataset: https://www.kaggle.com/datasets/syedhashirali260/tomato-leaf-disease-dataset-6-classes

[8] https://www.kaggle.com/code/ganiyuolalekan/model-selection-for-small-dataset

[9] https://www.kaggle.com/code/samanfatima7/tomato-leaf-disease-94-accuracy

[10] https://github.com/SmartAgroTechDY/TomatoLeafDatasetModel/blob/main/model_training.ipynb
