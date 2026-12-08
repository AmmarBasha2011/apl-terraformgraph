"""مولّد تلقائياً — مكتبة terraformgraph لـ APL.

مكتبة terraformgraph للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية terraformgraph، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TERRAFORMGRAPH_FUNCS = {
    "تيرافورمجراف_إعداد_لودير_إعداد_لودير": "terraformgraph.config_loader.ConfigLoader",
    "تيرافورمجراف_إعداد_لودير_إعداد_لودير_جلب_اجريجاتيون_روليس": "terraformgraph.config_loader.ConfigLoader.get_aggregation_rules",
    "تيرافورمجراف_إعداد_لودير_إعداد_لودير_جلب_فلات_اجريجاتيون_روليس": "terraformgraph.config_loader.ConfigLoader.get_flat_aggregation_rules",
    "تيرافورمجراف_إعداد_لودير_إعداد_لودير_جلب_لوجيكال_كونيكتيونس": "terraformgraph.config_loader.ConfigLoader.get_logical_connections",
    "تيرافورمجراف_اجريجاتور_VPC_ستروكتور": "terraformgraph.aggregator.VPCStructure",
    "تيرافورمجراف_اجريجاتور_VPC_ستروكتور_بويلدير": "terraformgraph.aggregator.VPCStructureBuilder",
    "تيرافورمجراف_اجريجاتور_VPC_ستروكتور_بويلدير_بويلد": "terraformgraph.aggregator.VPCStructureBuilder.build",
    "تيرافورمجراف_اجريجاتور_VPC_يندبوينت": "terraformgraph.aggregator.VPCEndpoint",
    "تيرافورمجراف_اجريجاتور_اجريجاتيد_نتيجة": "terraformgraph.aggregator.AggregatedResult",
    "تيرافورمجراف_اجريجاتور_افيلابيليتي_زون": "terraformgraph.aggregator.AvailabilityZone",
    "تيرافورمجراف_اجريجاتور_ريساورك_اجريجاتور": "terraformgraph.aggregator.ResourceAggregator",
    "تيرافورمجراف_اجريجاتور_ريساورك_اجريجاتور_اجريجات": "terraformgraph.aggregator.ResourceAggregator.aggregate",
    "تيرافورمجراف_اجريجاتور_ريساورك_اجريجاتور_جلب_اجريجاتيون_ميتاداتا": "terraformgraph.aggregator.ResourceAggregator.get_aggregation_metadata",
    "تيرافورمجراف_اجريجاتور_سوبنيت": "terraformgraph.aggregator.Subnet",
    "تيرافورمجراف_اجريجاتور_لوجيكال_سيرفيك": "terraformgraph.aggregator.LogicalService",
    "تيرافورمجراف_اجريجاتور_لوجيكال_كونيكتيون": "terraformgraph.aggregator.LogicalConnection",
    "تيرافورمجراف_بارسير_بارس_نتيجة": "terraformgraph.parser.ParseResult",
    "تيرافورمجراف_بارسير_تيرافورم_بارسير": "terraformgraph.parser.TerraformParser",
    "تيرافورمجراف_بارسير_تيرافورم_بارسير_بارس_ديريكتوري": "terraformgraph.parser.TerraformParser.parse_directory",
    "تيرافورمجراف_بارسير_تيرافورم_بارسير_بارس_ينفيرونمينت": "terraformgraph.parser.TerraformParser.parse_environment",
    "تيرافورمجراف_بارسير_تيرافورم_بارسير_جلب_حالة_نتيجة": "terraformgraph.parser.TerraformParser.get_state_result",
    "تيرافورمجراف_بارسير_تيرافورم_ريساورك": "terraformgraph.parser.TerraformResource",
    "تيرافورمجراف_بارسير_تيرافورم_ريساورك_جلب_ريسولفيد_ديسبلي_اسم": "terraformgraph.parser.TerraformResource.get_resolved_display_name",
    "تيرافورمجراف_بارسير_ريساورك_ريلاتيونشيب": "terraformgraph.parser.ResourceRelationship",
    "تيرافورمجراف_بارسير_مودول_استدعاء": "terraformgraph.parser.ModuleCall",
    "تيرافورمجراف_تيرافورم_تولس_بارس_حالة_جسون": "terraformgraph.terraform_tools.parse_state_json",
    "تيرافورمجراف_تيرافورم_تولس_تيرافورم_تولس_رونير": "terraformgraph.terraform_tools.TerraformToolsRunner",
    "تيرافورمجراف_تيرافورم_تولس_تيرافورم_تولس_رونير_تشيك_تيرافورم_افيلابل": "terraformgraph.terraform_tools.TerraformToolsRunner.check_terraform_available",
    "تيرافورمجراف_تيرافورم_تولس_تيرافورم_تولس_رونير_تشيك_ينيتياليزيد": "terraformgraph.terraform_tools.TerraformToolsRunner.check_initialized",
    "تيرافورمجراف_تيرافورم_تولس_تيرافورم_تولس_رونير_شغّل_شو_جسون": "terraformgraph.terraform_tools.TerraformToolsRunner.run_show_json",
    "تيرافورمجراف_تيرافورم_تولس_تيرافورم_حالة_ريساورك": "terraformgraph.terraform_tools.TerraformStateResource",
    "تيرافورمجراف_تيرافورم_تولس_تيرافورم_حالة_نتيجة": "terraformgraph.terraform_tools.TerraformStateResult",
    "تيرافورمجراف_تيرافورم_تولس_طبّق_حالة_إلى_ريساورك_يد": "terraformgraph.terraform_tools.map_state_to_resource_id",
    "تيرافورمجراف_رينديرير_HTML_رينديرير": "terraformgraph.renderer.HTMLRenderer",
    "تيرافورمجراف_رينديرير_HTML_رينديرير_ريندير_هتمل": "terraformgraph.renderer.HTMLRenderer.render_html",
    "تيرافورمجراف_رينديرير_SVG_رينديرير": "terraformgraph.renderer.SVGRenderer",
    "تيرافورمجراف_رينديرير_SVG_رينديرير_ريندير_سفج": "terraformgraph.renderer.SVGRenderer.render_svg",
    "تيرافورمجراف_فاريابل_ريسولفير_فاريابل_ريسولفير": "terraformgraph.variable_resolver.VariableResolver",
    "تيرافورمجراف_فاريابل_ريسولفير_فاريابل_ريسولفير_ترونكات_اسم": "terraformgraph.variable_resolver.VariableResolver.truncate_name",
    "تيرافورمجراف_فاريابل_ريسولفير_فاريابل_ريسولفير_جلب_فاريابل": "terraformgraph.variable_resolver.VariableResolver.get_variable",
    "تيرافورمجراف_فاريابل_ريسولفير_فاريابل_ريسولفير_جلب_لوكال": "terraformgraph.variable_resolver.VariableResolver.get_local",
    "تيرافورمجراف_فاريابل_ريسولفير_فاريابل_ريسولفير_ريسولف": "terraformgraph.variable_resolver.VariableResolver.resolve",
    "تيرافورمجراف_لياوت_بوسيتيون": "terraformgraph.layout.Position",
    "تيرافورمجراف_لياوت_سيرفيك_جمّع": "terraformgraph.layout.ServiceGroup",
    "تيرافورمجراف_لياوت_لياوت_إعداد": "terraformgraph.layout.LayoutConfig",
    "تيرافورمجراف_لياوت_لياوت_إعداد_سكاليد": "terraformgraph.layout.LayoutConfig.scaled",
    "تيرافورمجراف_لياوت_لياوت_ينجين": "terraformgraph.layout.LayoutEngine",
    "تيرافورمجراف_لياوت_لياوت_ينجين_كومبوت_لياوت": "terraformgraph.layout.LayoutEngine.compute_layout",
    "تيرافورمجراف_مين_مين": "terraformgraph.main.main",
    "تيرافورمجراف_يكونس_يكون_مابير": "terraformgraph.icons.IconMapper",
    "تيرافورمجراف_يكونس_يكون_مابير_جلب_ديسبلي_اسم": "terraformgraph.icons.IconMapper.get_display_name",
    "تيرافورمجراف_يكونس_يكون_مابير_جلب_كاتيجوري_كولور": "terraformgraph.icons.IconMapper.get_category_color",
    "تيرافورمجراف_يكونس_يكون_مابير_جلب_يكون_سفج": "terraformgraph.icons.IconMapper.get_icon_svg",
    "تيرافورمجراف_يكونس_يكون_مابير_جلب_يكون_مسار": "terraformgraph.icons.IconMapper.get_icon_path",
}

TERRAFORMGRAPH_CONSTS = {
    "تيرافورمجراف_اجريجاتور_TYPE_تشيكينج": "terraformgraph.aggregator.TYPE_CHECKING",
    "تيرافورمجراف_بارسير_TYPE_تشيكينج": "terraformgraph.parser.TYPE_CHECKING",
    "تيرافورمجراف_تيرافورم_تولس_تيرافورم_تولس_رونير_مهلة_SHOW": "terraformgraph.terraform_tools.TerraformToolsRunner.TIMEOUT_SHOW",
    "تيرافورمجراف_رينديرير_HTML_رينديرير_HTML_تيمبلات": "terraformgraph.renderer.HTMLRenderer.HTML_TEMPLATE",
    "تيرافورمجراف_رينديرير_TYPE_تشيكينج": "terraformgraph.renderer.TYPE_CHECKING",
    "تيرافورمجراف_لياوت_TYPE_تشيكينج": "terraformgraph.layout.TYPE_CHECKING",
    "تيرافورمجراف_مين_STATE_CACHE_FILE": "terraformgraph.main.STATE_CACHE_FILE",
}

IMPORT_MODULES = ['terraformgraph', 'terraformgraph.aggregator', 'terraformgraph.config_loader', 'terraformgraph.icons', 'terraformgraph.layout', 'terraformgraph.main', 'terraformgraph.parser', 'terraformgraph.renderer', 'terraformgraph.terraform_tools', 'terraformgraph.variable_resolver']
IMPORT_CHECK = r"(?<![\w.])(?:terraformgraph)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TERRAFORMGRAPH_HELP = [
    "# terraformgraph - مكتبة terraformgraph للغة APL",
]

_TERRAFORMGRAPH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _terraformgraph_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TERRAFORMGRAPH_CONSTS:
        return TERRAFORMGRAPH_CONSTS[word]
    if word in TERRAFORMGRAPH_FUNCS:
        return TERRAFORMGRAPH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TERRAFORMGRAPH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TERRAFORMGRAPH_TOKEN.sub(_terraformgraph_replace, text)
