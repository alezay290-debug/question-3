date = input("enter date(DD-MM-YYYY)")
parts = date.split("/")
if len(parts) !=3:
    print("error:invalid format")
else:
    d,m,y = parts[0],parts[1],parts[2]
if not(d.isdigit() and m.isdigit() and y.isdigit() and len(d)==2 and len(m)==2 and len(y)==4 ):
    print("error:format must be DD-MM-YYYY")
else:
    day=int(d)
    month=int(m)
    year=int(y)
if not(1<=year<=9999 and 1<=month<=12):
    print("error:invalid year or month")
else:
    is_leap=(year%4==0 and year%100!=0) or (year%400==0)
match month:
    case 1:
        month_name="january"
        max_days=31
        prev_days =0
    case 2:
        month_name="febraury"
        max_days= 29 if is_leap else 28
        prev_days=31
    case 3:
        month_name="march"
        max_days=31
        prev_days= 60 if is_leap else 59
    case 4:
        month_name="april"
        max_days=30
        prev_days=91 if is_leap else 90
    case 5:
        month_name="may"
        max_days=31
        prev_days=121 if is_leap else 120
    case 6:
        month_name="june"
        max_days=30
        prev_days=152 if is_leap else 151
    case 7:
        month_name="july"
        max_days=31
        prev_days=182 if is_leap else 181
    case 8:
        month_name="agust"
        max_days=31
        prev_days=213 if is_leap else 212
    case 9:
        month_name="september"
        max_days=30
        prev_days=244 if is_leap else 243
    case 10:
        month_name="october"
        max_days=31
        prev_days=274 if is_leap else 273
    case 11:
        month_name="november"
        max_days=30
        prev_days=305 if is_leap else 304
    case 12:
        month_name="december"
        max_days=31
        prev_days=335 if is_leap else 334 
if not(1<=day<=max_days):
         print(f"error:invalid days(max{max_days}days)")
else:
    day_of_year=prev_days+day
    total_days=366 if is_leap else 365
    remaining=total_days-day_of_year
    if month == 1 or month == 2:
        zm=month+12
        zy=year-1
    else:
        zm=month
        zy=year
    q=day 
    k=zy%100
    j=zy//100
    h=(q+13*(zm+1)//5+k+k//4+j//4+5*j)%7
    match h:
        case 0: weekday="saturday"
        case 1: weekday="sunday"
        case 2: weekday="monday"
        case 3: weekday="tuesday"
        case 4: weekday="wednesday"
        case 5: weekday="thursday"
        case 6: weekday="friday"
    print("valid date:",date)
    print("month:",month_name)
    print("day of the year:",day_of_year)
    print("days remaining:",remaining)
    print("weekday:",weekday)
    print("leap year:","yes" if is_leap else "no")
    
