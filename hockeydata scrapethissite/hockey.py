import requests
from bs4 import BeautifulSoup
import json
hockey_data = []
page = 1
while True:
    url = f"https://www.scrapethissite.com/pages/forms/?page_num={page}"
    response = requests.get(url)
    soup = BeautifulSoup(response.text,"html.parser")
    team_name = soup.find_all(class_="name")
    year_list = soup.find_all(class_="year")
    wins_list = soup.find_all(class_="wins")
    losses_list = soup.find_all(class_="losses")
    ot_losses_list = soup.find_all(class_="ot-losses")
    text_success_list = soup.find_all(class_="text-success")
    gf_list = soup.find_all(class_="gf")
    ga_list = soup.find_all(class_="ga")
    diff_success_list = soup.find_all(class_="text-success")
    if not team_name:
        break
    else:
        for name,year,wins,loss,ot,per,gf,ga,diff in zip(
                team_name,year_list,wins_list,losses_list,ot_losses_list,text_success_list,
                gf_list,ga_list,diff_success_list):
            hockey_data.append({
                "Country Name" : name.text.strip(),
                "Year" : year.text.strip(),
                "Wins" : wins.text.strip(),
                "Losses": loss.text.strip(),
                "OT Losses": ot.text.strip(),
                "Win %": per.text.strip(),
                "Goals For (GF)": gf.text.strip(),
                "Goals Against (GA)": ga.text.strip(),
                "Diff text-success":diff.text.strip()
            })
        page+=1
with open("hockey_data.json","w") as datafile:
    json.dump(hockey_data,datafile,indent=4)
print("✔ Data saved to hockey_data.json")