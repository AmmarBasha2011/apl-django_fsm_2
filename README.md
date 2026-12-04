# مكتبة django_fsm_2 للغة APL

مكتبة django_fsm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `django_fsm`.

## التثبيت

```
عمار مكتبة تحميل django_fsm_2
```

أو من داخل مشروعك:

```apl
استورد django_fsm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `django_fsm`، فلازم تكون متسطبة:

```
pip install django-fsm-2
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 60، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دجانجو_فسم_FSM_فيلد` | `django_fsm.FSMField` | دالة |
| `دجانجو_فسم_FSM_فيلد_ديسكريبتور` | `django_fsm.FSMFieldDescriptor` | دالة |
| `دجانجو_فسم_FSM_فيلد_ميكسين` | `django_fsm.FSMFieldMixin` | دالة |
| `دجانجو_فسم_FSM_فيلد_ميكسين_تشانج_حالة` | `django_fsm.FSMFieldMixin.change_state` | دالة |
| `دجانجو_فسم_FSM_فيلد_ميكسين_جلب_حالة` | `django_fsm.FSMFieldMixin.get_state` | دالة |
| `دجانجو_فسم_FSM_فيلد_ميكسين_جلب_كل_ترانسيتيونس` | `django_fsm.FSMFieldMixin.get_all_transitions` | دالة |
| `دجانجو_فسم_FSM_فيلد_ميكسين_ديكونستروكت` | `django_fsm.FSMFieldMixin.deconstruct` | دالة |
| `دجانجو_فسم_FSM_فيلد_ميكسين_ضبط_بروكسي` | `django_fsm.FSMFieldMixin.set_proxy` | دالة |
| `دجانجو_فسم_FSM_فيلد_ميكسين_ضبط_حالة` | `django_fsm.FSMFieldMixin.set_state` | دالة |
| `دجانجو_فسم_FSM_فيلد_ميكسين_كونتريبوت_إلى_كلاس` | `django_fsm.FSMFieldMixin.contribute_to_class` | دالة |
| `دجانجو_فسم_FSM_مفتاح_فيلد` | `django_fsm.FSMKeyField` | دالة |
| `دجانجو_فسم_FSM_مفتاح_فيلد_جلب_حالة` | `django_fsm.FSMKeyField.get_state` | دالة |
| `دجانجو_فسم_FSM_مفتاح_فيلد_ضبط_حالة` | `django_fsm.FSMKeyField.set_state` | دالة |
| `دجانجو_فسم_FSM_موديل_ميكسين` | `django_fsm.FSMModelMixin` | دالة |
| `دجانجو_فسم_FSM_موديل_ميكسين_ريفريش_فروم_دب` | `django_fsm.FSMModelMixin.refresh_from_db` | دالة |
| `دجانجو_فسم_FSM_ميتا` | `django_fsm.FSMMeta` | دالة |
| `دجانجو_فسم_FSM_ميتا_أضف_ترانسيتيون` | `django_fsm.FSMMeta.add_transition` | دالة |
| `دجانجو_فسم_FSM_ميتا_استثناء_حالة` | `django_fsm.FSMMeta.exception_state` | دالة |
| `دجانجو_فسم_FSM_ميتا_التالي_حالة` | `django_fsm.FSMMeta.next_state` | دالة |
| `دجانجو_فسم_FSM_ميتا_جلب_أول_ونميت_شرط` | `django_fsm.FSMMeta.get_first_unmet_condition` | دالة |
| `دجانجو_فسم_FSM_ميتا_جلب_ترانسيتيون` | `django_fsm.FSMMeta.get_transition` | دالة |
| `دجانجو_فسم_FSM_ميتا_كونديتيونس_ميت` | `django_fsm.FSMMeta.conditions_met` | دالة |
| `دجانجو_فسم_FSM_ميتا_يملك_ترانسيتيون` | `django_fsm.FSMMeta.has_transition` | دالة |
| `دجانجو_فسم_FSM_ميتا_يملك_ترانسيتيون_بيرم` | `django_fsm.FSMMeta.has_transition_perm` | دالة |
| `دجانجو_فسم_FSM_ينتيجير_فيلد` | `django_fsm.FSMIntegerField` | دالة |
| `دجانجو_فسم_GET_STATE` | `django_fsm.GET_STATE` | دالة |
| `دجانجو_فسم_GET_STATE_جلب_حالة` | `django_fsm.GET_STATE.get_state` | دالة |
| `دجانجو_فسم_ترانسيتيون` | `django_fsm.Transition` | دالة |
| `دجانجو_فسم_ترانسيتيون_2` | `django_fsm.transition` | دالة |
| `دجانجو_فسم_ترانسيتيون_يملك_بيرم` | `django_fsm.Transition.has_perm` | دالة |
| `دجانجو_فسم_جلب_افيلابل_FIELD_ترانسيتيونس` | `django_fsm.get_available_FIELD_transitions` | دالة |
| `دجانجو_فسم_جلب_افيلابل_وسير_FIELD_ترانسيتيونس` | `django_fsm.get_available_user_FIELD_transitions` | دالة |
| `دجانجو_فسم_جلب_كل_FIELD_ترانسيتيونس` | `django_fsm.get_all_FIELD_transitions` | دالة |
| `دجانجو_فسم_حالة` | `django_fsm.State` | دالة |
| `دجانجو_فسم_حالة_جلب_حالة` | `django_fsm.State.get_state` | دالة |
| `دجانجو_فسم_ريتورن_VALUE` | `django_fsm.RETURN_VALUE` | دالة |
| `دجانجو_فسم_ريتورن_VALUE_جلب_حالة` | `django_fsm.RETURN_VALUE.get_state` | دالة |
| `دجانجو_فسم_كان_بروسيد` | `django_fsm.can_proceed` | دالة |
| `دجانجو_فسم_كونتريب_ونفولد_ابس_ونفولد_فسم_إعداد` | `django_fsm.contrib.unfold.apps.UnfoldFsmConfig` | دالة |
| `دجانجو_فسم_كونكورينت_ترانسيتيون_ميكسين` | `django_fsm.ConcurrentTransitionMixin` | دالة |
| `دجانجو_فسم_كونكورينت_ترانسيتيون_ميكسين_ريفريش_فروم_دب` | `django_fsm.ConcurrentTransitionMixin.refresh_from_db` | دالة |
| `دجانجو_فسم_كونكورينت_ترانسيتيون_ميكسين_ساف` | `django_fsm.ConcurrentTransitionMixin.save` | دالة |
| `دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند` | `django_fsm.management.commands.graph_transitions.Command` | دالة |
| `دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_أضف_ارجومينتس` | `django_fsm.management.commands.graph_transitions.Command.add_arguments` | دالة |
| `دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_جلب_ترانسيتيون_يدج_اترس` | `django_fsm.management.commands.graph_transitions.Command.get_transition_edge_attrs` | دالة |
| `دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_جلب_حالة_نود_اترس` | `django_fsm.management.commands.graph_transitions.Command.get_state_node_attrs` | دالة |
| `دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_جينيرات_دوت` | `django_fsm.management.commands.graph_transitions.Command.generate_dot` | دالة |
| `دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_كل_فسم_فيلدس_بيانات` | `django_fsm.management.commands.graph_transitions.Command.all_fsm_fields_data` | دالة |
| `دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_نود_اسم` | `django_fsm.management.commands.graph_transitions.Command.node_name` | دالة |
| `دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_نود_لابيل` | `django_fsm.management.commands.graph_transitions.Command.node_label` | دالة |
| `دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_هاندل` | `django_fsm.management.commands.graph_transitions.Command.handle` | دالة |
| `دجانجو_فسم_ماناجيمينت_كوماندس_جراف_ترانسيتيونس_كوماند_واحد_فسم_فيلدس_بيانات` | `django_fsm.management.commands.graph_transitions.Command.one_fsm_fields_data` | دالة |
| `دجانجو_فسم_يكسيبتيونس_FSM_استثناء` | `django_fsm.exceptions.FSMException` | دالة |
| `دجانجو_فسم_يكسيبتيونس_ترانسيتيون_كونديتيونس_ونميت` | `django_fsm.exceptions.TransitionConditionsUnmet` | دالة |
| `دجانجو_فسم_يكسيبتيونس_ترانسيتيون_نوت_الويد` | `django_fsm.exceptions.TransitionNotAllowed` | دالة |
| `دجانجو_فسم_يكسيبتيونس_كونكورينت_ترانسيتيون` | `django_fsm.exceptions.ConcurrentTransition` | دالة |
| `دجانجو_فسم_يكسيبتيونس_نو_ترانسيتيون` | `django_fsm.exceptions.NoTransition` | دالة |
| `دجانجو_فسم_يكسيبتيونس_ينفاليد_ترانسيتيون` | `django_fsm.exceptions.InvalidTransition` | دالة |
| `دجانجو_فسم_يكسيبتيونس_ينفاليد_نتيجة_حالة` | `django_fsm.exceptions.InvalidResultState` | دالة |
| `دجانجو_فسم_يملك_ترانسيتيون_بيرم` | `django_fsm.has_transition_perm` | دالة |
| `دجانجو_فسم_ANY_OTHER_STATE` | `django_fsm.ANY_OTHER_STATE` | ثابت |
| `دجانجو_فسم_ANY_STATE` | `django_fsm.ANY_STATE` | ثابت |
