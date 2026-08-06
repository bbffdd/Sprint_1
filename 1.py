'''
C учётом, что требуется общее количество минут всех пяти временных значений
'''

timeseries = '1h 45m,360s,25m,30m 120s,2h 60s'

spl_tvars = timeseries.replace(',', ' ').split()
print(spl_tvars)
total_minutes = 0

for t_var in spl_tvars:
    if 'h' in t_var:
        hours = int(t_var.replace('h', ''))
        total_minutes += hours * 60
    elif 'm' in t_var:
        minutes = int(t_var.replace('m', ''))
        total_minutes += minutes
    elif 's' in t_var:
        seconds = int(t_var.replace('s', ''))
        total_minutes += seconds // 60

print(total_minutes)
