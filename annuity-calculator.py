import streamlit as st
#python -m streamlit run "file location"
tab1,tab2=st.tabs(["Annuity","."])

    
with tab1:
          pv=st.number_input("PV / Present Value (LKR)",value=100000.0,key="pv_1",min_value=0.0,step=1000.0)
          pmt=st.number_input("PMT / Payment (LKR)",value=5000.0,min_value=0.0,key="pmt_1",step=100.0)
         
          i=st.number_input("Annual interest rate (%)", min_value=0.00, value=5.00, key="i_1", step=0.01)
          i_dec=i/100
          t=st.number_input("Time period (Years)", min_value=0.0, value=1.0,key="t_1",step=0.1)
          m=st.selectbox("Periods per year",[1,2,4,12,365],key="periods_1")
          com=pv*(1+i_dec/m)**(m*t)
          if t == 0 and pmt==0:
                st.warning("Time period is 0 and  PMT is 0 : no time has passed, so Future Value equals PV.")
                st.metric(label="Future Value", value=f"{pv:,.2f} LKR")

                        
          if i==0 and pmt !=0 and t !=0:
                if st.button("Calculate",key="cal_1"):
                                        
                                st.info("0% interest: no compounding applied, returning PV + PMT × periods.")
                                st.metric(label="Future Value",value=f"{(pv+pmt*(m*t)):,.2f} LKR")
          if i==0 and pmt==0 and t !=0:
                if st.button("Calculate",key="cal_2"):
                                st.info("0% interest and PMT = 0: returning PV directly.")
                                st.metric(label="Future Value",value=f"{pv:,.2f} LKR")
                       

          if pmt>0 and i !=0:
                st.caption("Select payment timing")
                ty=st.selectbox("Timing",["Beginning of the year","End of the year"])
                if st.button("Calculate", key="cal_3"):
                                

                
                    if t>0:
                                if ty=="End of the year": 
                                                        fv=pmt*(((1+i_dec/m)**(m*t)-1)/(i_dec/m) )  + com 
                                                        st.metric(label="Future Value",value=f"{fv:,.2f} LKR")
                                                       
                                else:
                                                        fv=pmt*(((1+i_dec/m)**(m*t)-1)/(i_dec/m) ) *(1+i_dec/m) +com
                                                        st.metric(label="Future Value", value=f"{fv:,.2f} LKR")  
                                total_pri=pv+pmt*(m*t)
                                total_int=fv-total_pri
                                st.metric(label="Total principal", value=f"{total_pri:,.2f} LKR")
                                st.metric(label="Total interest earned", value=f"{total_int:,.2f} LKR")                                     
                    elif ty=="Beginning of the year" and pmt !=0:
                                 st.metric(label="Future Value", value=f"{(pv+pmt):,.2f} LKR") 
                    else:
                            st.metric(label="Future Value", value=f"{pv:,.2f} LKR")
                                                                            
          elif pmt==0 and i !=0 :
                if st.button("Calculate",key="cal_4"):
                                st.info("Since PMT is 0, FV is calculated using only the Present Value (PV).")
                                col1,col2,col3=st.columns(3)
                
                                with col1:
                                    st.metric(label="Future Value",value=f"{com:,.2f} LKR")
                                with col2:
                                    st.metric(label="Total Principal",value=f"{pv:,.2f} LKR")
                                with col3:
                                    st.metric(label="Total interest earned",value=f"{(com-pv):,.2f} LKR")

                                
                




