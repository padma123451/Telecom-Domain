import pickle
import streamlit as st
 
pickle_in = open('churning.pkl', 'rb') 
classifier = pickle.load(pickle_in)
 

st.cache_data()
# defining the function which will make the prediction using the data which the user inputs 
def prediction(customerID, gender, SeniorCitizen, Partner, Dependents,
       tenure, PhoneService, MultipleLines, InternetService,
       OnlineSecurity,OnlineBackup, DeviceProtection, TechSupport,
       StreamingTV, StreamingMovies, Contract, PaperlessBilling,
       PaymentMethod, MonthlyCharges,TotalCharges):   
 
    # Pre-processing user input    
    gender = 0 if gender == "Female" else 1
    Partner = 0 if Partner == "No" else 1
    Dependents = 0 if Dependents == "No" else 1
    PhoneService = 0 if PhoneService == "No" else 1
    PaperlessBilling = 0 if PaperlessBilling == "No" else 1

    map_3 = {"No": 0, "Yes": 1, "No internet service": 2}
    MultipleLines = map_3[MultipleLines]
    OnlineSecurity = map_3[OnlineSecurity]
    OnlineBackup = map_3[OnlineBackup]
    DeviceProtection = map_3[DeviceProtection]
    TechSupport = map_3[TechSupport]
    StreamingTV = map_3[StreamingTV]
    StreamingMovies = map_3[StreamingMovies]

    InternetService = {"Fiber optic": 0, "DSL": 1, "No internet service": 2}[InternetService]
    Contract = {"Month-to-month": 0, "One year": 1, "Two year": 2}[Contract]
    PaymentMethod = {
        "Electronic check": 0,
        "Mailed check": 1,
        "Bank transfer": 2,
        "Credit card": 3
    }[PaymentMethod]

   
    # Making predictions 
    prediction = classifier.predict([[customerID, gender, SeniorCitizen, Partner, Dependents,
       tenure, PhoneService, MultipleLines, InternetService,
       OnlineSecurity,OnlineBackup, DeviceProtection, TechSupport,
       StreamingTV, StreamingMovies, Contract, PaperlessBilling,
       PaymentMethod, MonthlyCharges,TotalCharges]])
     
    if prediction == 0:
        pred = 'Customer has not churned'
    else:
        pred = 'Customer has churned'
    return pred
      
  
# this is the main function in which we define our webpage  
def main():       
    # front end elements of the web page 
    html_temp = """ 
    <div style ="background-color:cyan;padding:13px"> 
    <h1 style ="color:black;text-align:center;">"Customer Churn Prediction"</h1> 
    </div> 
    """
      
    # display the front end aspect
    st.markdown(html_temp, unsafe_allow_html = True) 
      
    # following lines create boxes in which user can enter data required to make prediction 
    customerID = st.text_input("Enter a customerID")
    gender = st.selectbox('gender',("Female","Male"))
    SeniorCitizen = st.selectbox('SeniorCitizen',("0","1"))
    Partner = st.selectbox('Partner',("no","yes"))
    Dependents = st.selectbox('Dependents',("no","yes"))
    tenure = st.number_input('tenure')
    PhoneService = st.selectbox('PhoneService',("no","yes")) 
    MultipleLines = st.selectbox('MultipleLines',("no","yes","No phone service"))
    InternetService = st.selectbox('InternetService',("Fibre optic","DSL","No phone service"))
    OnlineSecurity = st.selectbox('OnlineSecurity',("no","yes","No phone service"))
    OnlineBackup = st.selectbox('OnlineBackup',("no","yes","No phone service"))
    DeviceProtection = st.selectbox('DeviceProtection',("no","yes","No phone service")) 
    TechSupport = st.selectbox('TechSupport',("no","yes","No phone service"))  
    StreamingTV = st.selectbox('StreamingTV',("no","yes","No phone service")) 
    StreamingMovies = st.selectbox('StreamingMovies',("no","yes","No phone service")) 
    Contract = st.selectbox('Contract',("Month-to-month","One year","Two year"))  
    PaperlessBilling = st.selectbox('PaperlessBilling',("no","yes")) 
    PaymentMethod = st.selectbox('Payment method',("Electronic check","Mailed check" ,"Bank transfer","Credit card"))
    MonthlyCharges = st.number_input("MONTHLYCHARGES") 
    TotalCharges = st.number_input("TOTALCHARGES")
    
      
    # when 'Predict' is clicked, make the prediction and store it 
    if st.button("Predict"): 
        result = prediction(customerID, gender, SeniorCitizen, Partner, Dependents,
       tenure, PhoneService, MultipleLines, InternetService,
       OnlineSecurity,OnlineBackup, DeviceProtection, TechSupport,
       StreamingTV, StreamingMovies, Contract, PaperlessBilling,
       PaymentMethod, MonthlyCharges,TotalCharges) 
       
        st.success('Report Results: {}'.format(result))
        
     
if __name__=='__main__': 
    main()
