from django.shortcuts import render, redirect
from django.conf import settings
from django.db.models import Count, Q
from django.contrib import messages

import pandas as pd
import os

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn import svm
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import VotingClassifier

from Remote_User.models import ClientRegister_Model, fraud_prediction


# LOGIN FUNCTION
def login(request):

    if request.method == "POST":

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        if not username or not password:
            messages.error(request, "Both username and password are required.")
            return render(request, 'RUser/login.html')

        try:
            enter = ClientRegister_Model.objects.get(
                username=username,
                password=password
            )

            request.session["userid"] = enter.id
            messages.success(request, "Welcome back, {}!".format(enter.username))
            return redirect('ViewYourProfile')

        except ClientRegister_Model.DoesNotExist:
            messages.error(request, "Invalid username or password.")

    return render(request, 'RUser/login.html')


def logout(request):
    request.session.flush()
    messages.info(request, "You have been logged out.")
    return redirect('login')


# REGISTER FUNCTION
def Register1(request):

    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        phoneno = request.POST.get('phoneno', '').strip()
        country = request.POST.get('country', '').strip()
        state = request.POST.get('state', '').strip()
        city = request.POST.get('city', '').strip()

        if not username or not email or not password:
            messages.error(request, "Please fill in all required fields (username, email, password).")
            return render(request, 'RUser/Register1.html')

        if ClientRegister_Model.objects.filter(username=username).exists():
            messages.error(request, "Username already taken. Please choose a different one.")
            return render(request, 'RUser/Register1.html')

        ClientRegister_Model.objects.create(
            username=username,
            email=email,
            password=password,
            phoneno=phoneno,
            country=country,
            state=state,
            city=city
        )

        messages.success(request, "Account created successfully! You can now log in.")
        return redirect('login')

    return render(request, 'RUser/Register1.html')


# PROFILE FUNCTION
def ViewYourProfile(request):

    userid = request.session.get('userid')

    if not userid:
        return redirect('login')

    obj = ClientRegister_Model.objects.get(id=userid)

    return render(request, 'RUser/ViewYourProfile.html', {'object': obj})


# FRAUD DETECTION FUNCTION
def Detect_Product_Review_Type(request):

    if not request.session.get('userid'):
        messages.info(request, "Please log in to detect reviews.")
        return redirect('login')

    if request.method == "POST":

        review = request.POST.get('keyword', '').strip()

        if not review:
            messages.error(request, "Please enter a review to analyze.")
            return render(request, 'RUser/Detect_Product_Review_Type.html')

        # Quick heuristic: detect common fraud/spam keywords before using ML
        fraud_keywords = ['scam', 'fake', 'fraud', 'counterfeit', 'ripoff', 'paid', 'spam']
        used_heuristic = False
        if any(keyword in review.lower() for keyword in fraud_keywords):
            val = 'Fraud Review'
            used_heuristic = True
        else:
            used_heuristic = False
            csv_path = os.path.join(settings.BASE_DIR, 'product_reviews.csv')

            if not os.path.exists(csv_path):
                return render(
                    request,
                    'RUser/Detect_Product_Review_Type.html',
                    {'objs': "Dataset file not found"}
                )

            df = pd.read_csv(csv_path)

            df['label'] = df.overall.apply(lambda x: 1 if x >= 3.0 else 0)

            cv = CountVectorizer()

            X = df['reviewText']
            y = df['label']

            X = cv.fit_transform(X)

            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.20
            )

            NB = MultinomialNB()
            lin_clf = svm.LinearSVC()
            reg = LogisticRegression(max_iter=1000)
            dtc = DecisionTreeClassifier()

            models = [
                ('naive_bayes', NB),
                ('svm', lin_clf),
                ('logistic', reg),
                ('decision_tree', dtc)
            ]

            classifier = VotingClassifier(models)
            classifier.fit(X_train, y_train)

            review_vector = cv.transform([review])

            prediction = int(classifier.predict(review_vector)[0])

            if prediction == 0:
                val = 'Fraud Review'
            else:
                val = 'No Fraud Review'

        fraud_prediction.objects.create(
            Product_Review=review,
            Prediction=val
        )

        return render(
            request,
            'RUser/Detect_Product_Review_Type.html',
            {
                'objs': val,
                'used_heuristic': used_heuristic,
            }
        )

    return render(request, 'RUser/Detect_Product_Review_Type.html')