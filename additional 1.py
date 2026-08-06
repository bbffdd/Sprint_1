types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

'''
Удаление дублей из списков с тикетами
'''
def remove_duplicates(ticket_list):
    seen = set()
    result = []
    for ticket in ticket_list:
        if ticket not in seen:
            seen.add(ticket)
            result.append(ticket)
    return result

'''
Связывание уровней критичности со списком уникальных тикетов
'''
def link_tickets_to_types(types_dict, tickets_dict):
    used_tickets = set()
    result = {}
    
    for level in sorted(tickets_dict.keys()):
        severity_name = types_dict[level]
        
        current_tickets = tickets_dict[level]
        
        unique_tickets = remove_duplicates(current_tickets)
        
        new_tickets = []
        for ticket in unique_tickets:
            if ticket not in used_tickets:
                new_tickets.append(ticket)
                used_tickets.add(ticket)

        result[severity_name] = new_tickets
    
    return result

tickets_by_type = link_tickets_to_types(types, tickets)
print(tickets_by_type)
