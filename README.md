# مكتبة terraformgraph للغة APL

مكتبة terraformgraph للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `terraformgraph`.

## التثبيت

```
عمار مكتبة تحميل terraformgraph
```

أو من داخل مشروعك:

```apl
استورد terraformgraph
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `terraformgraph`، فلازم تكون متسطبة:

```
pip install terraformgraph
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 54، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيرافورمجراف_إعداد_لودير_إعداد_لودير` | `terraformgraph.config_loader.ConfigLoader` | دالة |
| `تيرافورمجراف_إعداد_لودير_إعداد_لودير_جلب_اجريجاتيون_روليس` | `terraformgraph.config_loader.ConfigLoader.get_aggregation_rules` | دالة |
| `تيرافورمجراف_إعداد_لودير_إعداد_لودير_جلب_فلات_اجريجاتيون_روليس` | `terraformgraph.config_loader.ConfigLoader.get_flat_aggregation_rules` | دالة |
| `تيرافورمجراف_إعداد_لودير_إعداد_لودير_جلب_لوجيكال_كونيكتيونس` | `terraformgraph.config_loader.ConfigLoader.get_logical_connections` | دالة |
| `تيرافورمجراف_اجريجاتور_VPC_ستروكتور` | `terraformgraph.aggregator.VPCStructure` | دالة |
| `تيرافورمجراف_اجريجاتور_VPC_ستروكتور_بويلدير` | `terraformgraph.aggregator.VPCStructureBuilder` | دالة |
| `تيرافورمجراف_اجريجاتور_VPC_ستروكتور_بويلدير_بويلد` | `terraformgraph.aggregator.VPCStructureBuilder.build` | دالة |
| `تيرافورمجراف_اجريجاتور_VPC_يندبوينت` | `terraformgraph.aggregator.VPCEndpoint` | دالة |
| `تيرافورمجراف_اجريجاتور_اجريجاتيد_نتيجة` | `terraformgraph.aggregator.AggregatedResult` | دالة |
| `تيرافورمجراف_اجريجاتور_افيلابيليتي_زون` | `terraformgraph.aggregator.AvailabilityZone` | دالة |
| `تيرافورمجراف_اجريجاتور_ريساورك_اجريجاتور` | `terraformgraph.aggregator.ResourceAggregator` | دالة |
| `تيرافورمجراف_اجريجاتور_ريساورك_اجريجاتور_اجريجات` | `terraformgraph.aggregator.ResourceAggregator.aggregate` | دالة |
| `تيرافورمجراف_اجريجاتور_ريساورك_اجريجاتور_جلب_اجريجاتيون_ميتاداتا` | `terraformgraph.aggregator.ResourceAggregator.get_aggregation_metadata` | دالة |
| `تيرافورمجراف_اجريجاتور_سوبنيت` | `terraformgraph.aggregator.Subnet` | دالة |
| `تيرافورمجراف_اجريجاتور_لوجيكال_سيرفيك` | `terraformgraph.aggregator.LogicalService` | دالة |
| `تيرافورمجراف_اجريجاتور_لوجيكال_كونيكتيون` | `terraformgraph.aggregator.LogicalConnection` | دالة |
| `تيرافورمجراف_بارسير_بارس_نتيجة` | `terraformgraph.parser.ParseResult` | دالة |
| `تيرافورمجراف_بارسير_تيرافورم_بارسير` | `terraformgraph.parser.TerraformParser` | دالة |
| `تيرافورمجراف_بارسير_تيرافورم_بارسير_بارس_ديريكتوري` | `terraformgraph.parser.TerraformParser.parse_directory` | دالة |
| `تيرافورمجراف_بارسير_تيرافورم_بارسير_بارس_ينفيرونمينت` | `terraformgraph.parser.TerraformParser.parse_environment` | دالة |
| `تيرافورمجراف_بارسير_تيرافورم_بارسير_جلب_حالة_نتيجة` | `terraformgraph.parser.TerraformParser.get_state_result` | دالة |
| `تيرافورمجراف_بارسير_تيرافورم_ريساورك` | `terraformgraph.parser.TerraformResource` | دالة |
| `تيرافورمجراف_بارسير_تيرافورم_ريساورك_جلب_ريسولفيد_ديسبلي_اسم` | `terraformgraph.parser.TerraformResource.get_resolved_display_name` | دالة |
| `تيرافورمجراف_بارسير_ريساورك_ريلاتيونشيب` | `terraformgraph.parser.ResourceRelationship` | دالة |
| `تيرافورمجراف_بارسير_مودول_استدعاء` | `terraformgraph.parser.ModuleCall` | دالة |
| `تيرافورمجراف_تيرافورم_تولس_بارس_حالة_جسون` | `terraformgraph.terraform_tools.parse_state_json` | دالة |
| `تيرافورمجراف_تيرافورم_تولس_تيرافورم_تولس_رونير` | `terraformgraph.terraform_tools.TerraformToolsRunner` | دالة |
| `تيرافورمجراف_تيرافورم_تولس_تيرافورم_تولس_رونير_تشيك_تيرافورم_افيلابل` | `terraformgraph.terraform_tools.TerraformToolsRunner.check_terraform_available` | دالة |
| `تيرافورمجراف_تيرافورم_تولس_تيرافورم_تولس_رونير_تشيك_ينيتياليزيد` | `terraformgraph.terraform_tools.TerraformToolsRunner.check_initialized` | دالة |
| `تيرافورمجراف_تيرافورم_تولس_تيرافورم_تولس_رونير_شغّل_شو_جسون` | `terraformgraph.terraform_tools.TerraformToolsRunner.run_show_json` | دالة |
| `تيرافورمجراف_تيرافورم_تولس_تيرافورم_حالة_ريساورك` | `terraformgraph.terraform_tools.TerraformStateResource` | دالة |
| `تيرافورمجراف_تيرافورم_تولس_تيرافورم_حالة_نتيجة` | `terraformgraph.terraform_tools.TerraformStateResult` | دالة |
| `تيرافورمجراف_تيرافورم_تولس_طبّق_حالة_إلى_ريساورك_يد` | `terraformgraph.terraform_tools.map_state_to_resource_id` | دالة |
| `تيرافورمجراف_رينديرير_HTML_رينديرير` | `terraformgraph.renderer.HTMLRenderer` | دالة |
| `تيرافورمجراف_رينديرير_HTML_رينديرير_ريندير_هتمل` | `terraformgraph.renderer.HTMLRenderer.render_html` | دالة |
| `تيرافورمجراف_رينديرير_SVG_رينديرير` | `terraformgraph.renderer.SVGRenderer` | دالة |
| `تيرافورمجراف_رينديرير_SVG_رينديرير_ريندير_سفج` | `terraformgraph.renderer.SVGRenderer.render_svg` | دالة |
| `تيرافورمجراف_فاريابل_ريسولفير_فاريابل_ريسولفير` | `terraformgraph.variable_resolver.VariableResolver` | دالة |
| `تيرافورمجراف_فاريابل_ريسولفير_فاريابل_ريسولفير_ترونكات_اسم` | `terraformgraph.variable_resolver.VariableResolver.truncate_name` | دالة |
| `تيرافورمجراف_فاريابل_ريسولفير_فاريابل_ريسولفير_جلب_فاريابل` | `terraformgraph.variable_resolver.VariableResolver.get_variable` | دالة |
| `تيرافورمجراف_فاريابل_ريسولفير_فاريابل_ريسولفير_جلب_لوكال` | `terraformgraph.variable_resolver.VariableResolver.get_local` | دالة |
| `تيرافورمجراف_فاريابل_ريسولفير_فاريابل_ريسولفير_ريسولف` | `terraformgraph.variable_resolver.VariableResolver.resolve` | دالة |
| `تيرافورمجراف_لياوت_بوسيتيون` | `terraformgraph.layout.Position` | دالة |
| `تيرافورمجراف_لياوت_سيرفيك_جمّع` | `terraformgraph.layout.ServiceGroup` | دالة |
| `تيرافورمجراف_لياوت_لياوت_إعداد` | `terraformgraph.layout.LayoutConfig` | دالة |
| `تيرافورمجراف_لياوت_لياوت_إعداد_سكاليد` | `terraformgraph.layout.LayoutConfig.scaled` | دالة |
| `تيرافورمجراف_لياوت_لياوت_ينجين` | `terraformgraph.layout.LayoutEngine` | دالة |
| `تيرافورمجراف_لياوت_لياوت_ينجين_كومبوت_لياوت` | `terraformgraph.layout.LayoutEngine.compute_layout` | دالة |
| `تيرافورمجراف_مين_مين` | `terraformgraph.main.main` | دالة |
| `تيرافورمجراف_يكونس_يكون_مابير` | `terraformgraph.icons.IconMapper` | دالة |
| `تيرافورمجراف_يكونس_يكون_مابير_جلب_ديسبلي_اسم` | `terraformgraph.icons.IconMapper.get_display_name` | دالة |
| `تيرافورمجراف_يكونس_يكون_مابير_جلب_كاتيجوري_كولور` | `terraformgraph.icons.IconMapper.get_category_color` | دالة |
| `تيرافورمجراف_يكونس_يكون_مابير_جلب_يكون_سفج` | `terraformgraph.icons.IconMapper.get_icon_svg` | دالة |
| `تيرافورمجراف_يكونس_يكون_مابير_جلب_يكون_مسار` | `terraformgraph.icons.IconMapper.get_icon_path` | دالة |
| `تيرافورمجراف_اجريجاتور_TYPE_تشيكينج` | `terraformgraph.aggregator.TYPE_CHECKING` | ثابت |
| `تيرافورمجراف_بارسير_TYPE_تشيكينج` | `terraformgraph.parser.TYPE_CHECKING` | ثابت |
| `تيرافورمجراف_تيرافورم_تولس_تيرافورم_تولس_رونير_مهلة_SHOW` | `terraformgraph.terraform_tools.TerraformToolsRunner.TIMEOUT_SHOW` | ثابت |
| `تيرافورمجراف_رينديرير_HTML_رينديرير_HTML_تيمبلات` | `terraformgraph.renderer.HTMLRenderer.HTML_TEMPLATE` | ثابت |
| `تيرافورمجراف_رينديرير_TYPE_تشيكينج` | `terraformgraph.renderer.TYPE_CHECKING` | ثابت |
| `تيرافورمجراف_لياوت_TYPE_تشيكينج` | `terraformgraph.layout.TYPE_CHECKING` | ثابت |
| `تيرافورمجراف_مين_STATE_CACHE_FILE` | `terraformgraph.main.STATE_CACHE_FILE` | ثابت |
