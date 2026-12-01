percent ="80"
medal ="2"
enter_percent = input("enter percent")
enter_medal = input("enter medal")
percent_correct = enter_percent == percent
medal_correct = enter_medal == medal
logicsuccess = percent_correct or medal_correct
print("percent:",percent_correct)
print("medal:",medal_correct)
print("logic:",logicsuccess)
