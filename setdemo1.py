#create
python_team = {'ai','python' , 'sql'}
cloud_team ={'aws' ,'docker' ,'python'}

#1 find all the skills
#commom skills 
#skills of the team after removing the common skill

print(python_team | cloud_team)
print(python_team&cloud_team)
print(python_team-cloud_team)
