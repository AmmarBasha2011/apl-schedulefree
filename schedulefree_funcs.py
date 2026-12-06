"""مولّد تلقائياً — مكتبة schedulefree لـ APL.

مكتبة schedulefree للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية schedulefree، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCHEDULEFREE_FUNCS = {
    "ستشيدوليفري_ادامو_ستشيدوليفري_ادام_W_ستشيدول_فري": "schedulefree.adamw_schedulefree.AdamWScheduleFree",
    "ستشيدوليفري_ادامو_ستشيدوليفري_ادام_W_ستشيدول_فري_ترين": "schedulefree.adamw_schedulefree.AdamWScheduleFree.train",
    "ستشيدوليفري_ادامو_ستشيدوليفري_ادام_W_ستشيدول_فري_ستيب": "schedulefree.adamw_schedulefree.AdamWScheduleFree.step",
    "ستشيدوليفري_ادامو_ستشيدوليفري_ادام_W_ستشيدول_فري_يفال": "schedulefree.adamw_schedulefree.AdamWScheduleFree.eval",
    "ستشيدوليفري_ادامو_ستشيدوليفري_بابير_ادام_W_ستشيدول_فري_بابير": "schedulefree.adamw_schedulefree_paper.AdamWScheduleFreePaper",
    "ستشيدوليفري_ادامو_ستشيدوليفري_بابير_ادام_W_ستشيدول_فري_بابير_ترين": "schedulefree.adamw_schedulefree_paper.AdamWScheduleFreePaper.train",
    "ستشيدوليفري_ادامو_ستشيدوليفري_بابير_ادام_W_ستشيدول_فري_بابير_ستيب": "schedulefree.adamw_schedulefree_paper.AdamWScheduleFreePaper.step",
    "ستشيدوليفري_ادامو_ستشيدوليفري_بابير_ادام_W_ستشيدول_فري_بابير_يفال": "schedulefree.adamw_schedulefree_paper.AdamWScheduleFreePaper.eval",
    "ستشيدوليفري_ادامو_ستشيدوليفري_ريفيرينك_ادام_W_ستشيدول_فري_ريفيرينك": "schedulefree.adamw_schedulefree_reference.AdamWScheduleFreeReference",
    "ستشيدوليفري_ادامو_ستشيدوليفري_ريفيرينك_ادام_W_ستشيدول_فري_ريفيرينك_ترين": "schedulefree.adamw_schedulefree_reference.AdamWScheduleFreeReference.train",
    "ستشيدوليفري_ادامو_ستشيدوليفري_ريفيرينك_ادام_W_ستشيدول_فري_ريفيرينك_ستيب": "schedulefree.adamw_schedulefree_reference.AdamWScheduleFreeReference.step",
    "ستشيدوليفري_ادامو_ستشيدوليفري_ريفيرينك_ادام_W_ستشيدول_فري_ريفيرينك_يفال": "schedulefree.adamw_schedulefree_reference.AdamWScheduleFreeReference.eval",
    "ستشيدوليفري_ادامو_ستشيدوليفري_كلوسور_ادام_W_ستشيدول_فري_كلوسور": "schedulefree.adamw_schedulefree_closure.AdamWScheduleFreeClosure",
    "ستشيدوليفري_ادامو_ستشيدوليفري_كلوسور_ادام_W_ستشيدول_فري_كلوسور_ستيب": "schedulefree.adamw_schedulefree_closure.AdamWScheduleFreeClosure.step",
    "ستشيدوليفري_تيست_ستشيدوليفري_الكلوس": "schedulefree.test_schedulefree.allclose",
    "ستشيدوليفري_تيست_ستشيدوليفري_تيست_ستشيدوليفري_ادام": "schedulefree.test_schedulefree.test_schedulefree_adam",
    "ستشيدوليفري_تيست_ستشيدوليفري_تيست_ستشيدوليفري_رادام": "schedulefree.test_schedulefree.test_schedulefree_radam",
    "ستشيدوليفري_تيست_ستشيدوليفري_تيست_ستشيدوليفري_سجد": "schedulefree.test_schedulefree.test_schedulefree_sgd",
    "ستشيدوليفري_تيست_ستشيدوليفري_تيست_ستشيدوليفري_غلاف": "schedulefree.test_schedulefree.test_schedulefree_wrapper",
    "ستشيدوليفري_تيست_ستشيدوليفري_تيست_ستشيدوليفري_غلاف_ريفيرينك": "schedulefree.test_schedulefree.test_schedulefree_wrapper_reference",
    "ستشيدوليفري_تيست_ستشيدوليفري_تيست_فوريتش": "schedulefree.test_schedulefree.test_foreach",
    "ستشيدوليفري_تيست_ستشيدوليفري_تيست_كومبيل": "schedulefree.test_schedulefree.test_compile",
    "ستشيدوليفري_تيست_ستشيدوليفري_تيست_يكويف": "schedulefree.test_schedulefree.test_equiv",
    "ستشيدوليفري_تيست_ستشيدوليفري_كومبار_ستشيدوليفري_فيرسيونس": "schedulefree.test_schedulefree.compare_schedulefree_versions",
    "ستشيدوليفري_رادام_ستشيدوليفري_R_ادام_ستشيدول_فري": "schedulefree.radam_schedulefree.RAdamScheduleFree",
    "ستشيدوليفري_رادام_ستشيدوليفري_R_ادام_ستشيدول_فري_ترين": "schedulefree.radam_schedulefree.RAdamScheduleFree.train",
    "ستشيدوليفري_رادام_ستشيدوليفري_R_ادام_ستشيدول_فري_ستيب": "schedulefree.radam_schedulefree.RAdamScheduleFree.step",
    "ستشيدوليفري_رادام_ستشيدوليفري_R_ادام_ستشيدول_فري_يفال": "schedulefree.radam_schedulefree.RAdamScheduleFree.eval",
    "ستشيدوليفري_رادام_ستشيدوليفري_كلوسور_R_ادام_ستشيدول_فري_كلوسور": "schedulefree.radam_schedulefree_closure.RAdamScheduleFreeClosure",
    "ستشيدوليفري_رادام_ستشيدوليفري_كلوسور_R_ادام_ستشيدول_فري_كلوسور_ستيب": "schedulefree.radam_schedulefree_closure.RAdamScheduleFreeClosure.step",
    "ستشيدوليفري_سجد_ستشيدوليفري_SGD_ستشيدول_فري": "schedulefree.sgd_schedulefree.SGDScheduleFree",
    "ستشيدوليفري_سجد_ستشيدوليفري_SGD_ستشيدول_فري_ترين": "schedulefree.sgd_schedulefree.SGDScheduleFree.train",
    "ستشيدوليفري_سجد_ستشيدوليفري_SGD_ستشيدول_فري_ستيب": "schedulefree.sgd_schedulefree.SGDScheduleFree.step",
    "ستشيدوليفري_سجد_ستشيدوليفري_SGD_ستشيدول_فري_يفال": "schedulefree.sgd_schedulefree.SGDScheduleFree.eval",
    "ستشيدوليفري_سجد_ستشيدوليفري_ريفيرينك_SGD_ستشيدول_فري_ريفيرينك": "schedulefree.sgd_schedulefree_reference.SGDScheduleFreeReference",
    "ستشيدوليفري_سجد_ستشيدوليفري_ريفيرينك_SGD_ستشيدول_فري_ريفيرينك_ترين": "schedulefree.sgd_schedulefree_reference.SGDScheduleFreeReference.train",
    "ستشيدوليفري_سجد_ستشيدوليفري_ريفيرينك_SGD_ستشيدول_فري_ريفيرينك_ستيب": "schedulefree.sgd_schedulefree_reference.SGDScheduleFreeReference.step",
    "ستشيدوليفري_سجد_ستشيدوليفري_ريفيرينك_SGD_ستشيدول_فري_ريفيرينك_يفال": "schedulefree.sgd_schedulefree_reference.SGDScheduleFreeReference.eval",
    "ستشيدوليفري_سجد_ستشيدوليفري_كلوسور_SGD_ستشيدول_فري_كلوسور": "schedulefree.sgd_schedulefree_closure.SGDScheduleFreeClosure",
    "ستشيدوليفري_سجد_ستشيدوليفري_كلوسور_SGD_ستشيدول_فري_كلوسور_ستيب": "schedulefree.sgd_schedulefree_closure.SGDScheduleFreeClosure.step",
    "ستشيدوليفري_وراب_ستشيدوليفري_ريفيرينك_ستشيدول_فري_غلاف_ريفيرينك": "schedulefree.wrap_schedulefree_reference.ScheduleFreeWrapperReference",
    "ستشيدوليفري_وراب_ستشيدوليفري_ريفيرينك_ستشيدول_فري_غلاف_ريفيرينك_أضف_بارام_جمّع": "schedulefree.wrap_schedulefree_reference.ScheduleFreeWrapperReference.add_param_group",
    "ستشيدوليفري_وراب_ستشيدوليفري_ريفيرينك_ستشيدول_فري_غلاف_ريفيرينك_ترين": "schedulefree.wrap_schedulefree_reference.ScheduleFreeWrapperReference.train",
    "ستشيدوليفري_وراب_ستشيدوليفري_ريفيرينك_ستشيدول_فري_غلاف_ريفيرينك_حالة_قاموس": "schedulefree.wrap_schedulefree_reference.ScheduleFreeWrapperReference.state_dict",
    "ستشيدوليفري_وراب_ستشيدوليفري_ريفيرينك_ستشيدول_فري_غلاف_ريفيرينك_حمّل_حالة_قاموس": "schedulefree.wrap_schedulefree_reference.ScheduleFreeWrapperReference.load_state_dict",
    "ستشيدوليفري_وراب_ستشيدوليفري_ريفيرينك_ستشيدول_فري_غلاف_ريفيرينك_زيرو_جراد": "schedulefree.wrap_schedulefree_reference.ScheduleFreeWrapperReference.zero_grad",
    "ستشيدوليفري_وراب_ستشيدوليفري_ريفيرينك_ستشيدول_فري_غلاف_ريفيرينك_ستيب": "schedulefree.wrap_schedulefree_reference.ScheduleFreeWrapperReference.step",
    "ستشيدوليفري_وراب_ستشيدوليفري_ريفيرينك_ستشيدول_فري_غلاف_ريفيرينك_يفال": "schedulefree.wrap_schedulefree_reference.ScheduleFreeWrapperReference.eval",
    "ستشيدوليفري_وراب_ستشيدوليفري_ستشيدول_فري_غلاف": "schedulefree.wrap_schedulefree.ScheduleFreeWrapper",
    "ستشيدوليفري_وراب_ستشيدوليفري_ستشيدول_فري_غلاف_أضف_بارام_جمّع": "schedulefree.wrap_schedulefree.ScheduleFreeWrapper.add_param_group",
    "ستشيدوليفري_وراب_ستشيدوليفري_ستشيدول_فري_غلاف_ترين": "schedulefree.wrap_schedulefree.ScheduleFreeWrapper.train",
    "ستشيدوليفري_وراب_ستشيدوليفري_ستشيدول_فري_غلاف_حالة_قاموس": "schedulefree.wrap_schedulefree.ScheduleFreeWrapper.state_dict",
    "ستشيدوليفري_وراب_ستشيدوليفري_ستشيدول_فري_غلاف_حمّل_حالة_قاموس": "schedulefree.wrap_schedulefree.ScheduleFreeWrapper.load_state_dict",
    "ستشيدوليفري_وراب_ستشيدوليفري_ستشيدول_فري_غلاف_زيرو_جراد": "schedulefree.wrap_schedulefree.ScheduleFreeWrapper.zero_grad",
    "ستشيدوليفري_وراب_ستشيدوليفري_ستشيدول_فري_غلاف_ستيب": "schedulefree.wrap_schedulefree.ScheduleFreeWrapper.step",
    "ستشيدوليفري_وراب_ستشيدوليفري_ستشيدول_فري_غلاف_سواب": "schedulefree.wrap_schedulefree.ScheduleFreeWrapper.swap",
    "ستشيدوليفري_وراب_ستشيدوليفري_ستشيدول_فري_غلاف_يفال": "schedulefree.wrap_schedulefree.ScheduleFreeWrapper.eval",
}

SCHEDULEFREE_CONSTS = {
}

IMPORT_MODULES = ['schedulefree', 'schedulefree.adamw_schedulefree', 'schedulefree.adamw_schedulefree_closure', 'schedulefree.adamw_schedulefree_paper', 'schedulefree.adamw_schedulefree_reference', 'schedulefree.radam_schedulefree', 'schedulefree.radam_schedulefree_closure', 'schedulefree.sgd_schedulefree', 'schedulefree.sgd_schedulefree_closure', 'schedulefree.sgd_schedulefree_reference', 'schedulefree.test_schedulefree', 'schedulefree.wrap_schedulefree', 'schedulefree.wrap_schedulefree_reference']
IMPORT_CHECK = r"(?<![\w.])(?:schedulefree)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCHEDULEFREE_HELP = [
    "# schedulefree - مكتبة schedulefree للغة APL",
]

_SCHEDULEFREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _schedulefree_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCHEDULEFREE_CONSTS:
        return SCHEDULEFREE_CONSTS[word]
    if word in SCHEDULEFREE_FUNCS:
        return SCHEDULEFREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCHEDULEFREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCHEDULEFREE_TOKEN.sub(_schedulefree_replace, text)
