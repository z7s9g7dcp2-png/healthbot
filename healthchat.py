import pandas as pd

# load your data into a dataframe
df =pd.read_csv("health_data.csv")
# print(df)

print("Healthbot: Hello there,I am your Health assistance bot ask me about any symptoms")

while True:
    #1.Get the user input and ans store the same into a variable
    user_text = input("\n You:").lower()

    # print("User entered:",user_text)
    # break

    # 2.Check if the users want to exit
    if user_text == "quit":
        print("Healthbot:Goodbye!Nice to have been of service to you.Stay Healthy")
        break

    # create a variable that will store he details structured in the csv file
    found_answer =False

    # come up witha loop that loops through the entire data frame created before
    for index,row in df.iterrows():
        # clean up the keywords from the CSV row
        keywords_list = str(row['Keywords']).split(',')

        # Below we check every keyboard in that give row(Keyword)

        for word in keywords_list:
            clean_word = word.strip().lower()

            # if the  kwyword is inside of the user's sentence 
            if clean_word in user_text:
                print("Healthbot:",row["Responce"])
                found_answer = True
                break #stop looking at other keywords

        if found_answer:
            break #Stop looking at other answers since we already found a match

        # 4. If we went through the entire/whole CSV file and never found any match of the keywords
        # We need to display a messgae to the user

        if not found_answer:
            print("Healthbot:Sorry,I dont know that one,Try asking for something else.")




