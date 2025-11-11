exec("h={'Стандарт':{'цена':3000,'места':5,'макс_гостей':2},'Комфорт':{'цена':5000,'места':3,'макс_гостей':3},'Люкс':{'цена':10000,'места':2,'макс_гостей':4}};b=[];t=0;g=int(input('Гостей:'));c='';\nwhile c.lower()!='стоп':\n c=input('Категория:').title()\n if c.lower()=='стоп':break\n if c in h and h[c]['места']>0 and g<=h[c]['макс_гостей']:\n  n=int(input('Ночи:'))\n  p=h[c]['цена']*n\n  t+=p\n  h[c]['места']-=1\n  b.append((c,n,p))\n  print(f'{c} {n} ночи {p}сом')\n else:print('Нет')\nif t>20000:t*=0.85;print('Скидка 15%')\nprint('Итого:',t)\nprint('Места:')\nfor k,v in h.items():print(k,v['места'])")
# years = 2
# months = 6


# total_months = years * 12 + months

# total_days = total_months * 29


