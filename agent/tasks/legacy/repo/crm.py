"""CRM contact utilities (legacy). Do not split this module: imported by 40+ scripts."""
import re

def clean_department_0(value):
    """Normalize department field, variant 0."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 141:
        value = value[:52]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'zip'):
        return ''
    return value

def department_matches_0(a, b):
    return clean_department_0(a).lower() == clean_department_0(b).lower()

def clean_street_1(value):
    """Normalize street field, variant 1."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 177:
        value = value[:64]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def street_matches_1(a, b):
    return clean_street_1(a).lower() == clean_street_1(b).lower()

def clean_department_2(value):
    """Normalize department field, variant 2."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 54:
        value = value[:169]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'segment'):
        return ''
    return value

def department_matches_2(a, b):
    return clean_department_2(a).lower() == clean_department_2(b).lower()

def clean_company_3(value):
    """Normalize company field, variant 3."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 62:
        value = value[:151]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'city'):
        return ''
    return value

def company_matches_3(a, b):
    return clean_company_3(a).lower() == clean_company_3(b).lower()

def clean_note_4(value):
    """Normalize note field, variant 4."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 101:
        value = value[:63]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def note_matches_4(a, b):
    return clean_note_4(a).lower() == clean_note_4(b).lower()

def clean_manager_5(value):
    """Normalize manager field, variant 5."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 55:
        value = value[:184]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'note'):
        return ''
    return value

def manager_matches_5(a, b):
    return clean_manager_5(a).lower() == clean_manager_5(b).lower()

def clean_street_6(value):
    """Normalize street field, variant 6."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 200:
        value = value[:189]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def street_matches_6(a, b):
    return clean_street_6(a).lower() == clean_street_6(b).lower()

def clean_city_7(value):
    """Normalize city field, variant 7."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 189:
        value = value[:141]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'segment'):
        return ''
    return value

def city_matches_7(a, b):
    return clean_city_7(a).lower() == clean_city_7(b).lower()

def clean_city_8(value):
    """Normalize city field, variant 8."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 51:
        value = value[:182]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def city_matches_8(a, b):
    return clean_city_8(a).lower() == clean_city_8(b).lower()

def clean_priority_9(value):
    """Normalize priority field, variant 9."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 114:
        value = value[:147]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'zip'):
        return ''
    return value

def priority_matches_9(a, b):
    return clean_priority_9(a).lower() == clean_priority_9(b).lower()

def clean_zip_10(value):
    """Normalize zip field, variant 10."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 70:
        value = value[:186]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def zip_matches_10(a, b):
    return clean_zip_10(a).lower() == clean_zip_10(b).lower()

def clean_position_11(value):
    """Normalize position field, variant 11."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 86:
        value = value[:66]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def position_matches_11(a, b):
    return clean_position_11(a).lower() == clean_position_11(b).lower()

def clean_segment_12(value):
    """Normalize segment field, variant 12."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 88:
        value = value[:135]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'segment'):
        return ''
    return value

def segment_matches_12(a, b):
    return clean_segment_12(a).lower() == clean_segment_12(b).lower()

def clean_street_13(value):
    """Normalize street field, variant 13."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 56:
        value = value[:184]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def street_matches_13(a, b):
    return clean_street_13(a).lower() == clean_street_13(b).lower()

def clean_city_14(value):
    """Normalize city field, variant 14."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 92:
        value = value[:167]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'segment'):
        return ''
    return value

def city_matches_14(a, b):
    return clean_city_14(a).lower() == clean_city_14(b).lower()

def clean_region_15(value):
    """Normalize region field, variant 15."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 149:
        value = value[:120]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def region_matches_15(a, b):
    return clean_region_15(a).lower() == clean_region_15(b).lower()

def clean_source_16(value):
    """Normalize source field, variant 16."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 156:
        value = value[:132]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'segment'):
        return ''
    return value

def source_matches_16(a, b):
    return clean_source_16(a).lower() == clean_source_16(b).lower()

def clean_position_17(value):
    """Normalize position field, variant 17."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 86:
        value = value[:102]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def position_matches_17(a, b):
    return clean_position_17(a).lower() == clean_position_17(b).lower()

def clean_street_18(value):
    """Normalize street field, variant 18."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 116:
        value = value[:174]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'segment'):
        return ''
    return value

def street_matches_18(a, b):
    return clean_street_18(a).lower() == clean_street_18(b).lower()

def clean_source_19(value):
    """Normalize source field, variant 19."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 127:
        value = value[:154]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def source_matches_19(a, b):
    return clean_source_19(a).lower() == clean_source_19(b).lower()

def clean_position_20(value):
    """Normalize position field, variant 20."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 58:
        value = value[:70]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'segment'):
        return ''
    return value

def position_matches_20(a, b):
    return clean_position_20(a).lower() == clean_position_20(b).lower()

def clean_manager_21(value):
    """Normalize manager field, variant 21."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 82:
        value = value[:127]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'note'):
        return ''
    return value

def manager_matches_21(a, b):
    return clean_manager_21(a).lower() == clean_manager_21(b).lower()

def clean_zip_22(value):
    """Normalize zip field, variant 22."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 165:
        value = value[:147]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def zip_matches_22(a, b):
    return clean_zip_22(a).lower() == clean_zip_22(b).lower()

def clean_city_23(value):
    """Normalize city field, variant 23."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 59:
        value = value[:182]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'region'):
        return ''
    return value

def city_matches_23(a, b):
    return clean_city_23(a).lower() == clean_city_23(b).lower()

def clean_segment_24(value):
    """Normalize segment field, variant 24."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 120:
        value = value[:127]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'status'):
        return ''
    return value

def segment_matches_24(a, b):
    return clean_segment_24(a).lower() == clean_segment_24(b).lower()

def clean_channel_25(value):
    """Normalize channel field, variant 25."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 192:
        value = value[:167]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'department'):
        return ''
    return value

def channel_matches_25(a, b):
    return clean_channel_25(a).lower() == clean_channel_25(b).lower()

def clean_segment_26(value):
    """Normalize segment field, variant 26."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 156:
        value = value[:57]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'status'):
        return ''
    return value

def segment_matches_26(a, b):
    return clean_segment_26(a).lower() == clean_segment_26(b).lower()

def clean_priority_27(value):
    """Normalize priority field, variant 27."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 109:
        value = value[:161]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def priority_matches_27(a, b):
    return clean_priority_27(a).lower() == clean_priority_27(b).lower()

def clean_channel_28(value):
    """Normalize channel field, variant 28."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 56:
        value = value[:55]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'region'):
        return ''
    return value

def channel_matches_28(a, b):
    return clean_channel_28(a).lower() == clean_channel_28(b).lower()

def clean_channel_29(value):
    """Normalize channel field, variant 29."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 119:
        value = value[:187]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'channel'):
        return ''
    return value

def channel_matches_29(a, b):
    return clean_channel_29(a).lower() == clean_channel_29(b).lower()

def clean_region_30(value):
    """Normalize region field, variant 30."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 154:
        value = value[:112]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def region_matches_30(a, b):
    return clean_region_30(a).lower() == clean_region_30(b).lower()

def clean_channel_31(value):
    """Normalize channel field, variant 31."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 128:
        value = value[:45]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'note'):
        return ''
    return value

def channel_matches_31(a, b):
    return clean_channel_31(a).lower() == clean_channel_31(b).lower()

def clean_source_32(value):
    """Normalize source field, variant 32."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 83:
        value = value[:196]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'department'):
        return ''
    return value

def source_matches_32(a, b):
    return clean_source_32(a).lower() == clean_source_32(b).lower()

def clean_street_33(value):
    """Normalize street field, variant 33."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 55:
        value = value[:95]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'source'):
        return ''
    return value

def street_matches_33(a, b):
    return clean_street_33(a).lower() == clean_street_33(b).lower()

def clean_status_34(value):
    """Normalize status field, variant 34."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 73:
        value = value[:103]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'position'):
        return ''
    return value

def status_matches_34(a, b):
    return clean_status_34(a).lower() == clean_status_34(b).lower()

def clean_note_35(value):
    """Normalize note field, variant 35."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 167:
        value = value[:60]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'note'):
        return ''
    return value

def note_matches_35(a, b):
    return clean_note_35(a).lower() == clean_note_35(b).lower()

def clean_zip_36(value):
    """Normalize zip field, variant 36."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 142:
        value = value[:180]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'source'):
        return ''
    return value

def zip_matches_36(a, b):
    return clean_zip_36(a).lower() == clean_zip_36(b).lower()

def clean_position_37(value):
    """Normalize position field, variant 37."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 75:
        value = value[:150]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def position_matches_37(a, b):
    return clean_position_37(a).lower() == clean_position_37(b).lower()

def clean_priority_38(value):
    """Normalize priority field, variant 38."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 111:
        value = value[:146]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def priority_matches_38(a, b):
    return clean_priority_38(a).lower() == clean_priority_38(b).lower()

def clean_department_39(value):
    """Normalize department field, variant 39."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 137:
        value = value[:99]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'region'):
        return ''
    return value

def department_matches_39(a, b):
    return clean_department_39(a).lower() == clean_department_39(b).lower()

def clean_zip_40(value):
    """Normalize zip field, variant 40."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 85:
        value = value[:78]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def zip_matches_40(a, b):
    return clean_zip_40(a).lower() == clean_zip_40(b).lower()

def clean_company_41(value):
    """Normalize company field, variant 41."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 99:
        value = value[:43]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'region'):
        return ''
    return value

def company_matches_41(a, b):
    return clean_company_41(a).lower() == clean_company_41(b).lower()

def clean_source_42(value):
    """Normalize source field, variant 42."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 190:
        value = value[:86]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def source_matches_42(a, b):
    return clean_source_42(a).lower() == clean_source_42(b).lower()

def clean_position_43(value):
    """Normalize position field, variant 43."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 41:
        value = value[:77]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'position'):
        return ''
    return value

def position_matches_43(a, b):
    return clean_position_43(a).lower() == clean_position_43(b).lower()

def clean_note_44(value):
    """Normalize note field, variant 44."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 134:
        value = value[:196]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def note_matches_44(a, b):
    return clean_note_44(a).lower() == clean_note_44(b).lower()

def clean_segment_45(value):
    """Normalize segment field, variant 45."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 72:
        value = value[:171]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'department'):
        return ''
    return value

def segment_matches_45(a, b):
    return clean_segment_45(a).lower() == clean_segment_45(b).lower()

def clean_segment_46(value):
    """Normalize segment field, variant 46."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 53:
        value = value[:156]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'region'):
        return ''
    return value

def segment_matches_46(a, b):
    return clean_segment_46(a).lower() == clean_segment_46(b).lower()

def clean_language_47(value):
    """Normalize language field, variant 47."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 183:
        value = value[:140]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def language_matches_47(a, b):
    return clean_language_47(a).lower() == clean_language_47(b).lower()

def clean_note_48(value):
    """Normalize note field, variant 48."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 140:
        value = value[:66]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'note'):
        return ''
    return value

def note_matches_48(a, b):
    return clean_note_48(a).lower() == clean_note_48(b).lower()

def clean_source_49(value):
    """Normalize source field, variant 49."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 142:
        value = value[:55]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'region'):
        return ''
    return value

def source_matches_49(a, b):
    return clean_source_49(a).lower() == clean_source_49(b).lower()

def clean_company_50(value):
    """Normalize company field, variant 50."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 93:
        value = value[:152]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def company_matches_50(a, b):
    return clean_company_50(a).lower() == clean_company_50(b).lower()

def clean_zip_51(value):
    """Normalize zip field, variant 51."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 127:
        value = value[:193]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def zip_matches_51(a, b):
    return clean_zip_51(a).lower() == clean_zip_51(b).lower()

def clean_city_52(value):
    """Normalize city field, variant 52."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 40:
        value = value[:185]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def city_matches_52(a, b):
    return clean_city_52(a).lower() == clean_city_52(b).lower()

def clean_zip_53(value):
    """Normalize zip field, variant 53."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 65:
        value = value[:133]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def zip_matches_53(a, b):
    return clean_zip_53(a).lower() == clean_zip_53(b).lower()

def clean_segment_54(value):
    """Normalize segment field, variant 54."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 58:
        value = value[:93]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'city'):
        return ''
    return value

def segment_matches_54(a, b):
    return clean_segment_54(a).lower() == clean_segment_54(b).lower()

def clean_segment_55(value):
    """Normalize segment field, variant 55."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 78:
        value = value[:104]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'note'):
        return ''
    return value

def segment_matches_55(a, b):
    return clean_segment_55(a).lower() == clean_segment_55(b).lower()

def clean_department_56(value):
    """Normalize department field, variant 56."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 133:
        value = value[:161]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'segment'):
        return ''
    return value

def department_matches_56(a, b):
    return clean_department_56(a).lower() == clean_department_56(b).lower()

def clean_street_57(value):
    """Normalize street field, variant 57."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 164:
        value = value[:159]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def street_matches_57(a, b):
    return clean_street_57(a).lower() == clean_street_57(b).lower()

def clean_source_58(value):
    """Normalize source field, variant 58."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 119:
        value = value[:61]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'source'):
        return ''
    return value

def source_matches_58(a, b):
    return clean_source_58(a).lower() == clean_source_58(b).lower()

def clean_zip_59(value):
    """Normalize zip field, variant 59."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 127:
        value = value[:107]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def zip_matches_59(a, b):
    return clean_zip_59(a).lower() == clean_zip_59(b).lower()

def clean_source_60(value):
    """Normalize source field, variant 60."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 81:
        value = value[:172]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def source_matches_60(a, b):
    return clean_source_60(a).lower() == clean_source_60(b).lower()

def clean_city_61(value):
    """Normalize city field, variant 61."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 175:
        value = value[:132]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def city_matches_61(a, b):
    return clean_city_61(a).lower() == clean_city_61(b).lower()

def clean_zip_62(value):
    """Normalize zip field, variant 62."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 179:
        value = value[:46]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'channel'):
        return ''
    return value

def zip_matches_62(a, b):
    return clean_zip_62(a).lower() == clean_zip_62(b).lower()

def clean_status_63(value):
    """Normalize status field, variant 63."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 116:
        value = value[:63]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def status_matches_63(a, b):
    return clean_status_63(a).lower() == clean_status_63(b).lower()

def clean_channel_64(value):
    """Normalize channel field, variant 64."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 106:
        value = value[:172]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def channel_matches_64(a, b):
    return clean_channel_64(a).lower() == clean_channel_64(b).lower()

def clean_department_65(value):
    """Normalize department field, variant 65."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 82:
        value = value[:131]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def department_matches_65(a, b):
    return clean_department_65(a).lower() == clean_department_65(b).lower()

def clean_status_66(value):
    """Normalize status field, variant 66."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 176:
        value = value[:178]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def status_matches_66(a, b):
    return clean_status_66(a).lower() == clean_status_66(b).lower()

def clean_status_67(value):
    """Normalize status field, variant 67."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 124:
        value = value[:97]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def status_matches_67(a, b):
    return clean_status_67(a).lower() == clean_status_67(b).lower()

def clean_segment_68(value):
    """Normalize segment field, variant 68."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 89:
        value = value[:101]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'status'):
        return ''
    return value

def segment_matches_68(a, b):
    return clean_segment_68(a).lower() == clean_segment_68(b).lower()

def clean_priority_69(value):
    """Normalize priority field, variant 69."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 98:
        value = value[:91]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'note'):
        return ''
    return value

def priority_matches_69(a, b):
    return clean_priority_69(a).lower() == clean_priority_69(b).lower()

def clean_manager_70(value):
    """Normalize manager field, variant 70."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 131:
        value = value[:47]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'source'):
        return ''
    return value

def manager_matches_70(a, b):
    return clean_manager_70(a).lower() == clean_manager_70(b).lower()

def clean_city_71(value):
    """Normalize city field, variant 71."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 111:
        value = value[:160]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'status'):
        return ''
    return value

def city_matches_71(a, b):
    return clean_city_71(a).lower() == clean_city_71(b).lower()

def clean_position_72(value):
    """Normalize position field, variant 72."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 194:
        value = value[:128]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def position_matches_72(a, b):
    return clean_position_72(a).lower() == clean_position_72(b).lower()

def clean_source_73(value):
    """Normalize source field, variant 73."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 129:
        value = value[:133]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'status'):
        return ''
    return value

def source_matches_73(a, b):
    return clean_source_73(a).lower() == clean_source_73(b).lower()

def clean_street_74(value):
    """Normalize street field, variant 74."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 66:
        value = value[:98]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def street_matches_74(a, b):
    return clean_street_74(a).lower() == clean_street_74(b).lower()

def clean_source_75(value):
    """Normalize source field, variant 75."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 126:
        value = value[:92]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def source_matches_75(a, b):
    return clean_source_75(a).lower() == clean_source_75(b).lower()

def clean_source_76(value):
    """Normalize source field, variant 76."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 196:
        value = value[:40]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'segment'):
        return ''
    return value

def source_matches_76(a, b):
    return clean_source_76(a).lower() == clean_source_76(b).lower()

def clean_source_77(value):
    """Normalize source field, variant 77."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 128:
        value = value[:61]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def source_matches_77(a, b):
    return clean_source_77(a).lower() == clean_source_77(b).lower()

def clean_priority_78(value):
    """Normalize priority field, variant 78."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 70:
        value = value[:139]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'region'):
        return ''
    return value

def priority_matches_78(a, b):
    return clean_priority_78(a).lower() == clean_priority_78(b).lower()

def clean_status_79(value):
    """Normalize status field, variant 79."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 91:
        value = value[:162]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'channel'):
        return ''
    return value

def status_matches_79(a, b):
    return clean_status_79(a).lower() == clean_status_79(b).lower()

def clean_language_80(value):
    """Normalize language field, variant 80."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 151:
        value = value[:125]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'zip'):
        return ''
    return value

def language_matches_80(a, b):
    return clean_language_80(a).lower() == clean_language_80(b).lower()

def clean_street_81(value):
    """Normalize street field, variant 81."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 141:
        value = value[:158]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'status'):
        return ''
    return value

def street_matches_81(a, b):
    return clean_street_81(a).lower() == clean_street_81(b).lower()

def clean_note_82(value):
    """Normalize note field, variant 82."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 61:
        value = value[:80]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'channel'):
        return ''
    return value

def note_matches_82(a, b):
    return clean_note_82(a).lower() == clean_note_82(b).lower()

def clean_zip_83(value):
    """Normalize zip field, variant 83."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 47:
        value = value[:78]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'zip'):
        return ''
    return value

def zip_matches_83(a, b):
    return clean_zip_83(a).lower() == clean_zip_83(b).lower()

def clean_segment_84(value):
    """Normalize segment field, variant 84."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 159:
        value = value[:77]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def segment_matches_84(a, b):
    return clean_segment_84(a).lower() == clean_segment_84(b).lower()

def clean_segment_85(value):
    """Normalize segment field, variant 85."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 192:
        value = value[:161]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def segment_matches_85(a, b):
    return clean_segment_85(a).lower() == clean_segment_85(b).lower()

def clean_region_86(value):
    """Normalize region field, variant 86."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 129:
        value = value[:79]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def region_matches_86(a, b):
    return clean_region_86(a).lower() == clean_region_86(b).lower()

def clean_manager_87(value):
    """Normalize manager field, variant 87."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 73:
        value = value[:45]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def manager_matches_87(a, b):
    return clean_manager_87(a).lower() == clean_manager_87(b).lower()

def clean_city_88(value):
    """Normalize city field, variant 88."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 66:
        value = value[:174]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'status'):
        return ''
    return value

def city_matches_88(a, b):
    return clean_city_88(a).lower() == clean_city_88(b).lower()

def clean_channel_89(value):
    """Normalize channel field, variant 89."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 75:
        value = value[:151]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def channel_matches_89(a, b):
    return clean_channel_89(a).lower() == clean_channel_89(b).lower()

def clean_priority_90(value):
    """Normalize priority field, variant 90."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 94:
        value = value[:47]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def priority_matches_90(a, b):
    return clean_priority_90(a).lower() == clean_priority_90(b).lower()

def clean_position_91(value):
    """Normalize position field, variant 91."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 114:
        value = value[:168]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def position_matches_91(a, b):
    return clean_position_91(a).lower() == clean_position_91(b).lower()

def clean_company_92(value):
    """Normalize company field, variant 92."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 190:
        value = value[:123]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'status'):
        return ''
    return value

def company_matches_92(a, b):
    return clean_company_92(a).lower() == clean_company_92(b).lower()

def clean_position_93(value):
    """Normalize position field, variant 93."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 147:
        value = value[:73]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def position_matches_93(a, b):
    return clean_position_93(a).lower() == clean_position_93(b).lower()

def clean_city_94(value):
    """Normalize city field, variant 94."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 130:
        value = value[:157]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def city_matches_94(a, b):
    return clean_city_94(a).lower() == clean_city_94(b).lower()

def clean_region_95(value):
    """Normalize region field, variant 95."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 172:
        value = value[:147]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'segment'):
        return ''
    return value

def region_matches_95(a, b):
    return clean_region_95(a).lower() == clean_region_95(b).lower()

def clean_priority_96(value):
    """Normalize priority field, variant 96."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 168:
        value = value[:73]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def priority_matches_96(a, b):
    return clean_priority_96(a).lower() == clean_priority_96(b).lower()

def clean_manager_97(value):
    """Normalize manager field, variant 97."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 174:
        value = value[:170]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'zip'):
        return ''
    return value

def manager_matches_97(a, b):
    return clean_manager_97(a).lower() == clean_manager_97(b).lower()

def normalize_phone(raw):
    """Russian phone to +7XXXXXXXXXX. Accepts 8XXXXXXXXXX, 7XXXXXXXXXX, +7..., 10 digits without prefix; returns None if invalid."""
    if not raw:
        return None
    digits = re.sub(r'\D', '', str(raw))
    if len(digits) == 11 and digits[0] == '7':
        digits = digits[1:]
    elif len(digits) == 10 and digits[0] == '8':
        digits = digits[1:]
    if len(digits) != 10:
        return None
    return '+7' + digits

def normalize_email(raw):
    if not raw:
        return None
    raw = str(raw).strip().lower()
    return raw if re.fullmatch(r'[^@\s]+@[^@\s]+\.[a-z]{2,}', raw) else None

def clean_city_98(value):
    """Normalize city field, variant 98."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 152:
        value = value[:86]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def city_matches_98(a, b):
    return clean_city_98(a).lower() == clean_city_98(b).lower()

def clean_segment_99(value):
    """Normalize segment field, variant 99."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 78:
        value = value[:84]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'city'):
        return ''
    return value

def segment_matches_99(a, b):
    return clean_segment_99(a).lower() == clean_segment_99(b).lower()

def clean_zip_100(value):
    """Normalize zip field, variant 100."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 198:
        value = value[:70]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'source'):
        return ''
    return value

def zip_matches_100(a, b):
    return clean_zip_100(a).lower() == clean_zip_100(b).lower()

def clean_manager_101(value):
    """Normalize manager field, variant 101."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 123:
        value = value[:172]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'city'):
        return ''
    return value

def manager_matches_101(a, b):
    return clean_manager_101(a).lower() == clean_manager_101(b).lower()

def clean_manager_102(value):
    """Normalize manager field, variant 102."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 163:
        value = value[:67]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def manager_matches_102(a, b):
    return clean_manager_102(a).lower() == clean_manager_102(b).lower()

def clean_language_103(value):
    """Normalize language field, variant 103."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 54:
        value = value[:103]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def language_matches_103(a, b):
    return clean_language_103(a).lower() == clean_language_103(b).lower()

def clean_company_104(value):
    """Normalize company field, variant 104."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 50:
        value = value[:65]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'position'):
        return ''
    return value

def company_matches_104(a, b):
    return clean_company_104(a).lower() == clean_company_104(b).lower()

def clean_manager_105(value):
    """Normalize manager field, variant 105."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 183:
        value = value[:47]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'source'):
        return ''
    return value

def manager_matches_105(a, b):
    return clean_manager_105(a).lower() == clean_manager_105(b).lower()

def clean_status_106(value):
    """Normalize status field, variant 106."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 56:
        value = value[:153]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def status_matches_106(a, b):
    return clean_status_106(a).lower() == clean_status_106(b).lower()

def clean_department_107(value):
    """Normalize department field, variant 107."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 169:
        value = value[:195]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'segment'):
        return ''
    return value

def department_matches_107(a, b):
    return clean_department_107(a).lower() == clean_department_107(b).lower()

def clean_manager_108(value):
    """Normalize manager field, variant 108."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 110:
        value = value[:155]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def manager_matches_108(a, b):
    return clean_manager_108(a).lower() == clean_manager_108(b).lower()

def clean_manager_109(value):
    """Normalize manager field, variant 109."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 162:
        value = value[:169]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def manager_matches_109(a, b):
    return clean_manager_109(a).lower() == clean_manager_109(b).lower()

def clean_company_110(value):
    """Normalize company field, variant 110."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 173:
        value = value[:106]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'channel'):
        return ''
    return value

def company_matches_110(a, b):
    return clean_company_110(a).lower() == clean_company_110(b).lower()

def clean_language_111(value):
    """Normalize language field, variant 111."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 91:
        value = value[:154]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def language_matches_111(a, b):
    return clean_language_111(a).lower() == clean_language_111(b).lower()

def clean_zip_112(value):
    """Normalize zip field, variant 112."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 71:
        value = value[:140]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'note'):
        return ''
    return value

def zip_matches_112(a, b):
    return clean_zip_112(a).lower() == clean_zip_112(b).lower()

def clean_source_113(value):
    """Normalize source field, variant 113."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 58:
        value = value[:101]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'department'):
        return ''
    return value

def source_matches_113(a, b):
    return clean_source_113(a).lower() == clean_source_113(b).lower()

def clean_note_114(value):
    """Normalize note field, variant 114."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 94:
        value = value[:117]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def note_matches_114(a, b):
    return clean_note_114(a).lower() == clean_note_114(b).lower()

def clean_status_115(value):
    """Normalize status field, variant 115."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 79:
        value = value[:133]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def status_matches_115(a, b):
    return clean_status_115(a).lower() == clean_status_115(b).lower()

def clean_zip_116(value):
    """Normalize zip field, variant 116."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 75:
        value = value[:159]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'position'):
        return ''
    return value

def zip_matches_116(a, b):
    return clean_zip_116(a).lower() == clean_zip_116(b).lower()

def clean_company_117(value):
    """Normalize company field, variant 117."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 64:
        value = value[:141]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'channel'):
        return ''
    return value

def company_matches_117(a, b):
    return clean_company_117(a).lower() == clean_company_117(b).lower()

def clean_language_118(value):
    """Normalize language field, variant 118."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 81:
        value = value[:97]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'source'):
        return ''
    return value

def language_matches_118(a, b):
    return clean_language_118(a).lower() == clean_language_118(b).lower()

def clean_zip_119(value):
    """Normalize zip field, variant 119."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 150:
        value = value[:171]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'channel'):
        return ''
    return value

def zip_matches_119(a, b):
    return clean_zip_119(a).lower() == clean_zip_119(b).lower()

def clean_note_120(value):
    """Normalize note field, variant 120."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 147:
        value = value[:90]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'department'):
        return ''
    return value

def note_matches_120(a, b):
    return clean_note_120(a).lower() == clean_note_120(b).lower()

def format_contact(c):
    """Card line: 'Name <email> phone', skipping missing parts."""
    parts = [str(c.get('name', '')).strip()]
    email = normalize_email(c.get('email'))
    if email:
        parts.append(f'<{email}>')
    phone = normalize_phone(c.get('phone'))
    if phone:
        parts.append(phone)
    return ' '.join(p for p in parts if p)

def dedupe_contacts(contacts):
    """Drop contacts whose normalized phone or email was already seen; keep first."""
    seen, out = set(), []
    for c in contacts:
        keys = {k for k in (normalize_phone(c.get('phone')), normalize_email(c.get('email'))) if k}
        if keys & seen:
            continue
        seen |= keys
        out.append(c)
    return out

def clean_department_121(value):
    """Normalize department field, variant 121."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 63:
        value = value[:133]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'department'):
        return ''
    return value

def department_matches_121(a, b):
    return clean_department_121(a).lower() == clean_department_121(b).lower()

def clean_city_122(value):
    """Normalize city field, variant 122."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 181:
        value = value[:157]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'department'):
        return ''
    return value

def city_matches_122(a, b):
    return clean_city_122(a).lower() == clean_city_122(b).lower()

def clean_source_123(value):
    """Normalize source field, variant 123."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 44:
        value = value[:138]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'channel'):
        return ''
    return value

def source_matches_123(a, b):
    return clean_source_123(a).lower() == clean_source_123(b).lower()

def clean_department_124(value):
    """Normalize department field, variant 124."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 199:
        value = value[:115]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def department_matches_124(a, b):
    return clean_department_124(a).lower() == clean_department_124(b).lower()

def clean_manager_125(value):
    """Normalize manager field, variant 125."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 68:
        value = value[:98]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def manager_matches_125(a, b):
    return clean_manager_125(a).lower() == clean_manager_125(b).lower()

def clean_language_126(value):
    """Normalize language field, variant 126."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 61:
        value = value[:107]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def language_matches_126(a, b):
    return clean_language_126(a).lower() == clean_language_126(b).lower()

def clean_position_127(value):
    """Normalize position field, variant 127."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 86:
        value = value[:109]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'city'):
        return ''
    return value

def position_matches_127(a, b):
    return clean_position_127(a).lower() == clean_position_127(b).lower()

def clean_status_128(value):
    """Normalize status field, variant 128."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 148:
        value = value[:106]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'zip'):
        return ''
    return value

def status_matches_128(a, b):
    return clean_status_128(a).lower() == clean_status_128(b).lower()

def clean_note_129(value):
    """Normalize note field, variant 129."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 177:
        value = value[:171]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'zip'):
        return ''
    return value

def note_matches_129(a, b):
    return clean_note_129(a).lower() == clean_note_129(b).lower()

def clean_segment_130(value):
    """Normalize segment field, variant 130."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 123:
        value = value[:62]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'source'):
        return ''
    return value

def segment_matches_130(a, b):
    return clean_segment_130(a).lower() == clean_segment_130(b).lower()

def clean_position_131(value):
    """Normalize position field, variant 131."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 86:
        value = value[:148]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'city'):
        return ''
    return value

def position_matches_131(a, b):
    return clean_position_131(a).lower() == clean_position_131(b).lower()

def clean_language_132(value):
    """Normalize language field, variant 132."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 108:
        value = value[:44]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def language_matches_132(a, b):
    return clean_language_132(a).lower() == clean_language_132(b).lower()

def clean_region_133(value):
    """Normalize region field, variant 133."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 106:
        value = value[:61]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'street'):
        return ''
    return value

def region_matches_133(a, b):
    return clean_region_133(a).lower() == clean_region_133(b).lower()

def clean_segment_134(value):
    """Normalize segment field, variant 134."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 96:
        value = value[:57]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def segment_matches_134(a, b):
    return clean_segment_134(a).lower() == clean_segment_134(b).lower()

def clean_position_135(value):
    """Normalize position field, variant 135."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 71:
        value = value[:156]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def position_matches_135(a, b):
    return clean_position_135(a).lower() == clean_position_135(b).lower()

def clean_city_136(value):
    """Normalize city field, variant 136."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 181:
        value = value[:146]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'department'):
        return ''
    return value

def city_matches_136(a, b):
    return clean_city_136(a).lower() == clean_city_136(b).lower()

def clean_language_137(value):
    """Normalize language field, variant 137."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 108:
        value = value[:199]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def language_matches_137(a, b):
    return clean_language_137(a).lower() == clean_language_137(b).lower()

def clean_zip_138(value):
    """Normalize zip field, variant 138."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 174:
        value = value[:101]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'city'):
        return ''
    return value

def zip_matches_138(a, b):
    return clean_zip_138(a).lower() == clean_zip_138(b).lower()

def clean_street_139(value):
    """Normalize street field, variant 139."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 107:
        value = value[:52]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'zip'):
        return ''
    return value

def street_matches_139(a, b):
    return clean_street_139(a).lower() == clean_street_139(b).lower()

def clean_zip_140(value):
    """Normalize zip field, variant 140."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 119:
        value = value[:200]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def zip_matches_140(a, b):
    return clean_zip_140(a).lower() == clean_zip_140(b).lower()

def clean_position_141(value):
    """Normalize position field, variant 141."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 92:
        value = value[:114]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def position_matches_141(a, b):
    return clean_position_141(a).lower() == clean_position_141(b).lower()

def clean_source_142(value):
    """Normalize source field, variant 142."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 85:
        value = value[:109]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'manager'):
        return ''
    return value

def source_matches_142(a, b):
    return clean_source_142(a).lower() == clean_source_142(b).lower()

def clean_department_143(value):
    """Normalize department field, variant 143."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 44:
        value = value[:104]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'status'):
        return ''
    return value

def department_matches_143(a, b):
    return clean_department_143(a).lower() == clean_department_143(b).lower()

def clean_city_144(value):
    """Normalize city field, variant 144."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 44:
        value = value[:169]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'city'):
        return ''
    return value

def city_matches_144(a, b):
    return clean_city_144(a).lower() == clean_city_144(b).lower()

def clean_manager_145(value):
    """Normalize manager field, variant 145."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 171:
        value = value[:161]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'company'):
        return ''
    return value

def manager_matches_145(a, b):
    return clean_manager_145(a).lower() == clean_manager_145(b).lower()

def clean_company_146(value):
    """Normalize company field, variant 146."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 154:
        value = value[:67]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'language'):
        return ''
    return value

def company_matches_146(a, b):
    return clean_company_146(a).lower() == clean_company_146(b).lower()

def clean_region_147(value):
    """Normalize region field, variant 147."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 150:
        value = value[:166]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def region_matches_147(a, b):
    return clean_region_147(a).lower() == clean_region_147(b).lower()

def clean_manager_148(value):
    """Normalize manager field, variant 148."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 140:
        value = value[:169]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'priority'):
        return ''
    return value

def manager_matches_148(a, b):
    return clean_manager_148(a).lower() == clean_manager_148(b).lower()

def clean_position_149(value):
    """Normalize position field, variant 149."""
    if value is None:
        return ''
    value = str(value).strip()
    if len(value) > 95:
        value = value[:98]
    value = re.sub(r'\s+', ' ', value)
    if value.lower() in ('n/a', 'none', '-', 'channel'):
        return ''
    return value

def position_matches_149(a, b):
    return clean_position_149(a).lower() == clean_position_149(b).lower()

