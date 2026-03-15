CREATE DATABASE IF NOT EXISTS fraud_detection_in_online_product_review
CHARACTER SET utf8mb4
COLLATE utf8mb4_general_ci;

USE fraud_detection_in_online_product_review;

--------------------------------------------------
-- USER REGISTRATION TABLE
--------------------------------------------------

CREATE TABLE remote_user_clientregister_model (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    phoneno VARCHAR(20),
    country VARCHAR(50),
    state VARCHAR(50),
    city VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

--------------------------------------------------
-- FRAUD PREDICTION RESULTS
--------------------------------------------------

CREATE TABLE remote_user_fraud_prediction (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_review TEXT NOT NULL,
    prediction VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

--------------------------------------------------
-- MODEL ACCURACY TABLE
--------------------------------------------------

CREATE TABLE remote_user_detection_accuracy (
    id INT AUTO_INCREMENT PRIMARY KEY,
    names VARCHAR(100) NOT NULL,
    ratio DECIMAL(6,3) NOT NULL
);

INSERT INTO remote_user_detection_accuracy (names, ratio) VALUES
('Naive Bayes',96.534),
('SVM',95.544),
('Logistic Regression',96.039),
('Decision Tree Classifier',95.049);

--------------------------------------------------
-- FRAUD VS NON FRAUD RATIO
--------------------------------------------------

CREATE TABLE remote_user_detection_ratio (
    id INT AUTO_INCREMENT PRIMARY KEY,
    names VARCHAR(100) NOT NULL,
    ratio DECIMAL(6,3) NOT NULL
);

INSERT INTO remote_user_detection_ratio (names, ratio) VALUES
('Fraud Review',26.315),
('No Fraud Review',73.684);

--------------------------------------------------
-- INDEXES FOR PERFORMANCE
--------------------------------------------------

CREATE INDEX idx_prediction ON remote_user_fraud_prediction(prediction);
CREATE INDEX idx_username ON remote_user_clientregister_model(username);