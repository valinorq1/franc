"""Jinja2 фильтры для шаблонов"""

def format_month(month_num):
    """Конвертирует номер месяца в название на французском"""
    months = {
        '1': 'Janvier', '01': 'Janvier',
        '2': 'Février', '02': 'Février',
        '3': 'Mars', '03': 'Mars',
        '4': 'Avril', '04': 'Avril',
        '5': 'Mai', '05': 'Mai',
        '6': 'Juin', '06': 'Juin',
        '7': 'Juillet', '07': 'Juillet',
        '8': 'Août', '08': 'Août',
        '9': 'Septembre', '09': 'Septembre',
        '10': 'Octobre',
        '11': 'Novembre',
        '12': 'Décembre'
    }
    return months.get(str(month_num), str(month_num))


def format_price(value):
    """Форматирует цену с пробелами как разделителями тысяч"""
    if value is None:
        return '-'
    try:
        # Форматируем с запятой как десятичным разделителем
        formatted = f"{float(value):,.2f}".replace(',', ' ').replace('.', ',')
        return f"{formatted} €"
    except (ValueError, TypeError):
        return '-'
