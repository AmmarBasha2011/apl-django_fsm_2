"""مولّد تلقائياً — مكتبة django_fsm_2 لـ APL.

مكتبة django_fsm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_fsm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_FSM_2_FUNCS = {
    "دجانجو_فسم_FSM_فيلد": "django_fsm.FSMField",
    "دجانجو_فسم_FSM_فيلد_ديسكريبتور": "django_fsm.FSMFieldDescriptor",
    "دجانجو_فسم_FSM_فيلد_ميكسين": "django_fsm.FSMFieldMixin",
    "دجانجو_فسم_FSM_فيلد_ميكسين_تشانج_حالة": "django_fsm.FSMFieldMixin.change_state",
    "دجانجو_فسم_FSM_فيلد_ميكسين_جلب_حالة": "django_fsm.FSMFieldMixin.get_state",
    "دجانجو_فسم_FSM_فيلد_ميكسين_جلب_كل_ترانسيتيونس": "django_fsm.FSMFieldMixin.get_all_transitions",
    "دجانجو_فسم_FSM_فيلد_ميكسين_ديكونستروكت": "django_fsm.FSMFieldMixin.deconstruct",
    "دجانجو_فسم_FSM_فيلد_ميكسين_ضبط_بروكسي": "django_fsm.FSMFieldMixin.set_proxy",
    "دجانجو_فسم_FSM_فيلد_ميكسين_ضبط_حالة": "django_fsm.FSMFieldMixin.set_state",
    "دجانجو_فسم_FSM_فيلد_ميكسين_كونتريبوت_إلى_كلاس": "django_fsm.FSMFieldMixin.contribute_to_class",
    "دجانجو_فسم_FSM_مفتاح_فيلد": "django_fsm.FSMKeyField",
    "دجانجو_فسم_FSM_مفتاح_فيلد_جلب_حالة": "django_fsm.FSMKeyField.get_state",
    "دجانجو_فسم_FSM_مفتاح_فيلد_ضبط_حالة": "django_fsm.FSMKeyField.set_state",
    "دجانجو_فسم_FSM_موديل_ميكسين": "django_fsm.FSMModelMixin",
    "دجانجو_فسم_FSM_موديل_ميكسين_ريفريش_فروم_دب": "django_fsm.FSMModelMixin.refresh_from_db",
    "دجانجو_فسم_FSM_ميتا": "django_fsm.FSMMeta",
    "دجانجو_فسم_FSM_ميتا_أضف_ترانسيتيون": "django_fsm.FSMMeta.add_transition",
    "دجانجو_فسم_FSM_ميتا_استثناء_حالة": "django_fsm.FSMMeta.exception_state",
    "دجانجو_فسم_FSM_ميتا_التالي_حالة": "django_fsm.FSMMeta.next_state",
    "دجانجو_فسم_FSM_ميتا_جلب_أول_ونميت_شرط": "django_fsm.FSMMeta.get_first_unmet_condition",
    "دجانجو_فسم_FSM_ميتا_جلب_ترانسيتيون": "django_fsm.FSMMeta.get_transition",
    "دجانجو_فسم_FSM_ميتا_كونديتيونس_ميت": "django_fsm.FSMMeta.conditions_met",
    "دجانجو_فسم_FSM_ميتا_يملك_ترانسيتيون": "django_fsm.FSMMeta.has_transition",
    "دجانجو_فسم_FSM_ميتا_يملك_ترانسيتيون_بيرم": "django_fsm.FSMMeta.has_transition_perm",
    "دجانجو_فسم_FSM_ينتيجير_فيلد": "django_fsm.FSMIntegerField",
    "دجانجو_فسم_GET_STATE": "django_fsm.GET_STATE",
    "دجانجو_فسم_GET_STATE_جلب_حالة": "django_fsm.GET_STATE.get_state",
    "دجانجو_فسم_ترانسيتيون": "django_fsm.Transition",
    "دجانجو_فسم_ترانسيتيون_2": "django_fsm.transition",
    "دجانجو_فسم_ترانسيتيون_يملك_بيرم": "django_fsm.Transition.has_perm",
    "دجانجو_فسم_جلب_افيلابل_FIELD_ترانسيتيونس": "django_fsm.get_available_FIELD_transitions",
    "دجانجو_فسم_جلب_افيلابل_وسير_FIELD_ترانسيتيونس": "django_fsm.get_available_user_FIELD_transitions",
    "دجانجو_فسم_جلب_كل_FIELD_ترانسيتيونس": "django_fsm.get_all_FIELD_transitions",
    "دجانجو_فسم_حالة": "django_fsm.State",
    "دجانجو_فسم_حالة_جلب_حالة": "django_fsm.State.get_state",
    "دجانجو_فسم_ريتورن_VALUE": "django_fsm.RETURN_VALUE",
    "دجانجو_فسم_ريتورن_VALUE_جلب_حالة": "django_fsm.RETURN_VALUE.get_state",
    "دجانجو_فسم_كان_بروسيد": "django_fsm.can_proceed",
    "دجانجو_فسم_كونتريب_ونفولد_ابس_ونفولد_فسم_إعداد": "django_fsm.contrib.unfold.apps.UnfoldFsmConfig",
    "دجانجو_فسم_كونكورينت_ترانسيتيون_ميكسين": "django_fsm.ConcurrentTransitionMixin",
    "دجانجو_فسم_كونكورينت_ترانسيتيون_ميكسين_ريفريش_فروم_دب": "django_fsm.ConcurrentTransitionMixin.refresh_from_db",
    "دجانجو_فسم_كونكورينت_ترانسيتيون_ميكسين_ساف": "django_fsm.ConcurrentTransitionMixin.save",
    "دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند": "django_fsm.management.commands.graph_transitions.Command",
    "دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_أضف_ارجومينتس": "django_fsm.management.commands.graph_transitions.Command.add_arguments",
    "دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_جلب_ترانسيتيون_يدج_اترس": "django_fsm.management.commands.graph_transitions.Command.get_transition_edge_attrs",
    "دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_جلب_حالة_نود_اترس": "django_fsm.management.commands.graph_transitions.Command.get_state_node_attrs",
    "دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_جينيرات_دوت": "django_fsm.management.commands.graph_transitions.Command.generate_dot",
    "دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_كل_فسم_فيلدس_بيانات": "django_fsm.management.commands.graph_transitions.Command.all_fsm_fields_data",
    "دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_نود_اسم": "django_fsm.management.commands.graph_transitions.Command.node_name",
    "دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_نود_لابيل": "django_fsm.management.commands.graph_transitions.Command.node_label",
    "دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_هاندل": "django_fsm.management.commands.graph_transitions.Command.handle",
    "دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_واحد_فسم_فيلدس_بيانات": "django_fsm.management.commands.graph_transitions.Command.one_fsm_fields_data",
    "دجانجو_فسم_يكسيبتيونس_FSM_استثناء": "django_fsm.exceptions.FSMException",
    "دجانجو_فسم_يكسيبتيونس_ترانسيتيون_كونديتيونس_ونميت": "django_fsm.exceptions.TransitionConditionsUnmet",
    "دجانجو_فسم_يكسيبتيونس_ترانسيتيون_نوت_الويد": "django_fsm.exceptions.TransitionNotAllowed",
    "دجانجو_فسم_يكسيبتيونس_كونكورينت_ترانسيتيون": "django_fsm.exceptions.ConcurrentTransition",
    "دجانجو_فسم_يكسيبتيونس_نو_ترانسيتيون": "django_fsm.exceptions.NoTransition",
    "دجانجو_فسم_يكسيبتيونس_ينفاليد_ترانسيتيون": "django_fsm.exceptions.InvalidTransition",
    "دجانجو_فسم_يكسيبتيونس_ينفاليد_نتيجة_حالة": "django_fsm.exceptions.InvalidResultState",
    "دجانجو_فسم_يملك_ترانسيتيون_بيرم": "django_fsm.has_transition_perm",
}

DJANGO_FSM_2_CONSTS = {
    "دجانجو_فسم_ANY_OTHER_STATE": "django_fsm.ANY_OTHER_STATE",
    "دجانجو_فسم_ANY_STATE": "django_fsm.ANY_STATE",
}

IMPORT_MODULES = ['django_fsm', 'django_fsm.contrib.unfold.apps', 'django_fsm.exceptions', 'django_fsm.management.commands.graph_transitions']
IMPORT_CHECK = r"(?<![\w.])(?:django_fsm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_FSM_2_HELP = [
    "# django_fsm_2 - مكتبة django_fsm للغة APL",
]

_DJANGO_FSM_2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_fsm_2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_FSM_2_CONSTS:
        return DJANGO_FSM_2_CONSTS[word]
    if word in DJANGO_FSM_2_FUNCS:
        return DJANGO_FSM_2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_FSM_2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_FSM_2_TOKEN.sub(_django_fsm_2_replace, text)
