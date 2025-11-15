#https://www.accuweather.com/en/in/bengaluru/204108/weather-forecast/204108
# user agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36
#'<span"header-temp">27'
#'<span class="unit">C</span>'
#'<span class="phrase">Cloudy</span>'

from requests_html import HTMLSession

def weather():
    s=HTMLSession()
    query= "bangalore"
    url=f'https://www.accuweather.com/en/in/bengaluru/204108/weather-forecast/204108 +{query}'
    r=s.get(url,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'})
    temp=r.html.find('<span"header-temp">27', first=True).text
     #print(temp)
    unit=r.html.find('<span class="unit">C</span>', first=True).text    
     #print(unit)                   
    dese=r.html.find('<span class="phrase">Cloudy</span>', first=True).text 
     #print(dese)
    return temp+"" +unit+"" +dese
