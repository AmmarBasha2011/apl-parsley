Last updated: 2026-12-04

# مكتبة parsley للغة APL

مكتبة ometa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ometa`.

## التثبيت

```
عمار مكتبة تحميل parsley
```

أو من داخل مشروعك:

```apl
استورد ometa
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ometa`، فلازم تكون متسطبة:

```
pip install Parsley
```

## الكلمات اللي بتضيفها

**200 عنصراً عربياً** (الدوال: 198، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وميتا_بروتوكول_بارسير_بروتوكول` | `ometa.protocol.ParserProtocol` | دالة |
| `وميتا_بروتوكول_بارسير_بروتوكول_بيانات_ريسيفيد` | `ometa.protocol.ParserProtocol.dataReceived` | دالة |
| `وميتا_بروتوكول_بارسير_بروتوكول_كونيكتيون_لوست` | `ometa.protocol.ParserProtocol.connectionLost` | دالة |
| `وميتا_بروتوكول_بارسير_بروتوكول_كونيكتيون_ماد` | `ometa.protocol.ParserProtocol.connectionMade` | دالة |
| `وميتا_بويلدير_اكتب_بيثون` | `ometa.builder.writePython` | دالة |
| `وميتا_بويلدير_بيثون_وريتير` | `ometa.builder.PythonWriter` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_اوتبوت` | `ometa.builder.PythonWriter.output` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_ابلي` | `ometa.builder.PythonWriter.generate_Apply` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_اكتيون` | `ometa.builder.PythonWriter.generate_Action` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_اند` | `ometa.builder.PythonWriter.generate_And` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_بالضبط` | `ometa.builder.PythonWriter.generate_Exactly` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_بيثون` | `ometa.builder.PythonWriter.generate_Python` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_بيند` | `ometa.builder.PythonWriter.generate_Bind` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_توكين` | `ometa.builder.PythonWriter.generate_Token` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_تيرم_باتيرن` | `ometa.builder.PythonWriter.generate_TermPattern` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_جرامار` | `ometa.builder.PythonWriter.generate_Grammar` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_رول` | `ometa.builder.PythonWriter.generate_Rule` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_فوريجن_ابلي` | `ometa.builder.PythonWriter.generate_ForeignApply` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_قائمة` | `ometa.builder.PythonWriter.generate_List` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_كثير` | `ometa.builder.PythonWriter.generate_Many` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_كثير_1` | `ometa.builder.PythonWriter.generate_Many1` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_كرر` | `ometa.builder.PythonWriter.generate_Repeat` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_كونسوميد_حسب` | `ometa.builder.PythonWriter.generate_ConsumedBy` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_لابيل` | `ometa.builder.PythonWriter.generate_Label` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_لوكاهيد` | `ometa.builder.PythonWriter.generate_Lookahead` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_محمول` | `ometa.builder.PythonWriter.generate_Predicate` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_نص_تيمبلات` | `ometa.builder.PythonWriter.generate_StringTemplate` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_نوت` | `ometa.builder.PythonWriter.generate_Not` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_وبتيونال` | `ometa.builder.PythonWriter.generate_Optional` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_جينيرات_ور` | `ometa.builder.PythonWriter.generate_Or` | دالة |
| `وميتا_بويلدير_بيثون_وريتير_كومبيل_بيثون_يكسبر` | `ometa.builder.PythonWriter.compilePythonExpr` | دالة |
| `وميتا_بويلدير_تيرم_اكتيون_بيثون_وريتير` | `ometa.builder.TermActionPythonWriter` | دالة |
| `وميتا_بويلدير_تيرم_اكتيون_بيثون_وريتير_جينيرات_اكتيون` | `ometa.builder.TermActionPythonWriter.generate_Action` | دالة |
| `وميتا_بويلدير_تيرم_اكتيون_بيثون_وريتير_جينيرات_بيثون` | `ometa.builder.TermActionPythonWriter.generate_Python` | دالة |
| `وميتا_بويلدير_تيرم_اكتيون_بيثون_وريتير_جينيرات_محمول` | `ometa.builder.TermActionPythonWriter.generate_Predicate` | دالة |
| `وميتا_بويلدير_جينيراتيد_كود_لودير` | `ometa.builder.GeneratedCodeLoader` | دالة |
| `وميتا_بويلدير_جينيراتيد_كود_لودير_جلب_ساورك` | `ometa.builder.GeneratedCodeLoader.get_source` | دالة |
| `وميتا_بويلدير_مودول_فروم_جرامار` | `ometa.builder.moduleFromGrammar` | دالة |
| `وميتا_بويلدير_نص_وريتير` | `ometa.builder.TextWriter` | دالة |
| `وميتا_بويلدير_نص_وريتير_وريتيلن` | `ometa.builder.TextWriter.writeln` | دالة |
| `وميتا_بويلدير_نص_وريتير_يندينت` | `ometa.builder.TextWriter.indent` | دالة |
| `وميتا_توب_ترامبولينيد_بارسير` | `ometa.tube.TrampolinedParser` | دالة |
| `وميتا_توب_ترامبولينيد_بارسير_ريسيف` | `ometa.tube.TrampolinedParser.receive` | دالة |
| `وميتا_جرامار_تيرم_O_ميتا` | `ometa.grammar.TermOMeta` | دالة |
| `وميتا_جرامار_تيرم_O_ميتا_اكتب_تيرم` | `ometa.grammar.TermOMeta.writeTerm` | دالة |
| `وميتا_جرامار_تيرم_O_ميتا_رول_تيرم` | `ometa.grammar.TermOMeta.rule_term` | دالة |
| `وميتا_جرامار_تيرم_O_ميتا_رول_تيرم_ارجليست` | `ometa.grammar.TermOMeta.rule_term_arglist` | دالة |
| `وميتا_جرامار_تيرم_O_ميتا_ماك_جرامار` | `ometa.grammar.TermOMeta.makeGrammar` | دالة |
| `وميتا_جرامار_حمّل_جرامار` | `ometa.grammar.loadGrammar` | دالة |
| `وميتا_رونتيم_EOF_خطأ` | `ometa.runtime.EOFError` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس` | `ometa.runtime.OMetaBase` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_ابلي` | `ometa.runtime.OMetaBase.apply` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_بالضبط` | `ometa.runtime.OMetaBase.exactly` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_بريد` | `ometa.runtime.OMetaBase.pred` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_توكين` | `ometa.runtime.OMetaBase.token` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_ديجيت` | `ometa.runtime.OMetaBase.digit` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_رول_انيثينج` | `ometa.runtime.OMetaBase.rule_anything` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_رول_بالضبط` | `ometa.runtime.OMetaBase.rule_exactly` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_رول_توكين` | `ometa.runtime.OMetaBase.rule_token` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_رول_ديجيت` | `ometa.runtime.OMetaBase.rule_digit` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_رول_سباسيس` | `ometa.runtime.OMetaBase.rule_spaces` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_رول_ليتير` | `ometa.runtime.OMetaBase.rule_letter` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_رول_ليتير_ور_ديجيت` | `ometa.runtime.OMetaBase.rule_letterOrDigit` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_رول_نهاية` | `ometa.runtime.OMetaBase.rule_end` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_رول_وس` | `ometa.runtime.OMetaBase.rule_ws` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_سترينجتيمبلات` | `ometa.runtime.OMetaBase.stringtemplate` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_سوبير_ابلي` | `ometa.runtime.OMetaBase.superApply` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_فوريجن_ابلي` | `ometa.runtime.OMetaBase.foreignApply` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_كثير` | `ometa.runtime.OMetaBase.many` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_كرر` | `ometa.runtime.OMetaBase.repeat` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_كونسوميدبي` | `ometa.runtime.OMetaBase.consumedby` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_كونسيدير_خطأ` | `ometa.runtime.OMetaBase.considerError` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_لابيل` | `ometa.runtime.OMetaBase.label` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_لوكاهيد` | `ometa.runtime.OMetaBase.lookahead` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_ليتير` | `ometa.runtime.OMetaBase.letter` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_ليتير_ور_ديجيت` | `ometa.runtime.OMetaBase.letterOrDigit` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_ليستباتيرن` | `ometa.runtime.OMetaBase.listpattern` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_نهاية` | `ometa.runtime.OMetaBase.end` | دالة |
| `وميتا_رونتيم_O_ميتا_أساس_يت_وهيتيسباك` | `ometa.runtime.OMetaBase.eatWhitespace` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس` | `ometa.runtime.OMetaGrammarBase` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_ابليكاتيون_ارجس` | `ometa.runtime.OMetaGrammarBase.applicationArgs` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_بارس_جرامار` | `ometa.runtime.OMetaGrammarBase.parseGrammar` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_بدء_سبان` | `ometa.runtime.OMetaGrammarBase.startSpan` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_بيثون_يكسبر` | `ometa.runtime.OMetaGrammarBase.pythonExpr` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_جلب_سبان` | `ometa.runtime.OMetaGrammarBase.getSpan` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_رول_سباسيس` | `ometa.runtime.OMetaGrammarBase.rule_spaces` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_رول_قيمة_يكسبر` | `ometa.runtime.OMetaGrammarBase.ruleValueExpr` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_سيمانتيك_اكتيون_يكسبر` | `ometa.runtime.OMetaGrammarBase.semanticActionExpr` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_سيمانتيك_محمول_يكسبر` | `ometa.runtime.OMetaGrammarBase.semanticPredicateExpr` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_ماك_جرامار` | `ometa.runtime.OMetaGrammarBase.makeGrammar` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_هل_تري` | `ometa.runtime.OMetaGrammarBase.isTree` | دالة |
| `وميتا_رونتيم_O_ميتا_جرامار_أساس_يت_وهيتيسباك` | `ometa.runtime.OMetaGrammarBase.eatWhitespace` | دالة |
| `وميتا_رونتيم_اربط_يرورس` | `ometa.runtime.joinErrors` | دالة |
| `وميتا_رونتيم_ارج_ينبوت` | `ometa.runtime.ArgInput` | دالة |
| `وميتا_رونتيم_ارج_ينبوت_ادفانك_حسب` | `ometa.runtime.ArgInput.advanceBy` | دالة |
| `وميتا_رونتيم_ارج_ينبوت_جلب_ميمو` | `ometa.runtime.ArgInput.getMemo` | دالة |
| `وميتا_رونتيم_ارج_ينبوت_ذيل` | `ometa.runtime.ArgInput.tail` | دالة |
| `وميتا_رونتيم_ارج_ينبوت_رأس` | `ometa.runtime.ArgInput.head` | دالة |
| `وميتا_رونتيم_ارج_ينبوت_شريحة` | `ometa.runtime.ArgInput.slice` | دالة |
| `وميتا_رونتيم_ارج_ينبوت_ضبط_ميمو` | `ometa.runtime.ArgInput.setMemo` | دالة |
| `وميتا_رونتيم_ارج_ينبوت_نول_خطأ` | `ometa.runtime.ArgInput.nullError` | دالة |
| `وميتا_رونتيم_بارس_خطأ` | `ometa.runtime.ParseError` | دالة |
| `وميتا_رونتيم_بارس_خطأ_فورمات_خطأ` | `ometa.runtime.ParseError.formatError` | دالة |
| `وميتا_رونتيم_بارس_خطأ_فورمات_ريسون` | `ometa.runtime.ParseError.formatReason` | دالة |
| `وميتا_رونتيم_بارس_خطأ_ميرج_ويث` | `ometa.runtime.ParseError.mergeWith` | دالة |
| `وميتا_رونتيم_بارس_خطأ_ويث_ميساج` | `ometa.runtime.ParseError.withMessage` | دالة |
| `وميتا_رونتيم_تري_ترانسفورمير_أساس` | `ometa.runtime.TreeTransformerBase` | دالة |
| `وميتا_رونتيم_تري_ترانسفورمير_أساس_بالضبط` | `ometa.runtime.TreeTransformerBase.exactly` | دالة |
| `وميتا_رونتيم_تري_ترانسفورمير_أساس_ترانسفورم` | `ometa.runtime.TreeTransformerBase.transform` | دالة |
| `وميتا_رونتيم_تري_ترانسفورمير_أساس_تيرمباتيرن` | `ometa.runtime.TreeTransformerBase.termpattern` | دالة |
| `وميتا_رونتيم_تري_ترانسفورمير_أساس_رول_بالضبط` | `ometa.runtime.TreeTransformerBase.rule_exactly` | دالة |
| `وميتا_رونتيم_تري_ترانسفورمير_أساس_رول_ترانسفورم` | `ometa.runtime.TreeTransformerBase.rule_transform` | دالة |
| `وميتا_رونتيم_تري_ترانسفورمير_أساس_رول_نول` | `ometa.runtime.TreeTransformerBase.rule_null` | دالة |
| `وميتا_رونتيم_تري_ترانسفورمير_أساس_رول_ونكنون_تيرم` | `ometa.runtime.TreeTransformerBase.rule_unknown_term` | دالة |
| `وميتا_رونتيم_تشاراكتير` | `ometa.runtime.character` | دالة |
| `وميتا_رونتيم_ورابيد_قيمة_ينبوت_تدفق` | `ometa.runtime.WrappedValueInputStream` | دالة |
| `وميتا_رونتيم_ورابيد_قيمة_ينبوت_تدفق_ادفانك_حسب` | `ometa.runtime.WrappedValueInputStream.advanceBy` | دالة |
| `وميتا_رونتيم_ورابيد_قيمة_ينبوت_تدفق_ذيل` | `ometa.runtime.WrappedValueInputStream.tail` | دالة |
| `وميتا_رونتيم_ورابيد_قيمة_ينبوت_تدفق_رأس` | `ometa.runtime.WrappedValueInputStream.head` | دالة |
| `وميتا_رونتيم_ورابيد_قيمة_ينبوت_تدفق_شريحة` | `ometa.runtime.WrappedValueInputStream.slice` | دالة |
| `وميتا_رونتيم_ونيكود_تشاراكتير` | `ometa.runtime.unicodeCharacter` | دالة |
| `وميتا_رونتيم_يسار_ريكورسيون` | `ometa.runtime.LeftRecursion` | دالة |
| `وميتا_رونتيم_يكسبيكتيد` | `ometa.runtime.expected` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق` | `ometa.runtime.InputStream` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق_ادفانك_حسب` | `ometa.runtime.InputStream.advanceBy` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق_بريف` | `ometa.runtime.InputStream.prev` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق_جلب_ميمو` | `ometa.runtime.InputStream.getMemo` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق_ذيل` | `ometa.runtime.InputStream.tail` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق_رأس` | `ometa.runtime.InputStream.head` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق_شريحة` | `ometa.runtime.InputStream.slice` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق_ضبط_ميمو` | `ometa.runtime.InputStream.setMemo` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق_فروم_ملف` | `ometa.runtime.InputStream.fromFile` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق_فروم_نص` | `ometa.runtime.InputStream.fromText` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق_فروم_يتيرابل` | `ometa.runtime.InputStream.fromIterable` | دالة |
| `وميتا_رونتيم_ينبوت_تدفق_نول_خطأ` | `ometa.runtime.InputStream.nullError` | دالة |
| `وميتا_رونتيم_يوف` | `ometa.runtime.eof` | دالة |
| `وميتا_فم_بويلدير_اكتب_بيتيكود` | `ometa.vm_builder.writeBytecode` | دالة |
| `وميتا_فم_بويلدير_اكتب_بيتيكود_جرامار` | `ometa.vm_builder.writeBytecodeGrammar` | دالة |
| `وميتا_فم_بويلدير_اكتب_بيتيكود_رول` | `ometa.vm_builder.writeBytecodeRule` | دالة |
| `وميتا_فم_بويلدير_بيتيكود_إلى_بيثون` | `ometa.vm_builder.bytecodeToPython` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير` | `ometa.vm_builder.PythonWriter` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_اوتبوت` | `ometa.vm_builder.PythonWriter.output` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_ابلي` | `ometa.vm_builder.PythonWriter.generate_Apply` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_اكتيون` | `ometa.vm_builder.PythonWriter.generate_Action` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_اند` | `ometa.vm_builder.PythonWriter.generate_And` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_بالضبط` | `ometa.vm_builder.PythonWriter.generate_Exactly` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_بيثون` | `ometa.vm_builder.PythonWriter.generate_Python` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_بيند` | `ometa.vm_builder.PythonWriter.generate_Bind` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_توكين` | `ometa.vm_builder.PythonWriter.generate_Token` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_تيرم_باتيرن` | `ometa.vm_builder.PythonWriter.generate_TermPattern` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_جرامار` | `ometa.vm_builder.PythonWriter.generate_Grammar` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_رول` | `ometa.vm_builder.PythonWriter.generate_Rule` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_فوريجن_ابلي` | `ometa.vm_builder.PythonWriter.generate_ForeignApply` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_قائمة` | `ometa.vm_builder.PythonWriter.generate_List` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_كثير` | `ometa.vm_builder.PythonWriter.generate_Many` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_كثير_1` | `ometa.vm_builder.PythonWriter.generate_Many1` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_كرر` | `ometa.vm_builder.PythonWriter.generate_Repeat` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_كونسوميد_حسب` | `ometa.vm_builder.PythonWriter.generate_ConsumedBy` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_لوكاهيد` | `ometa.vm_builder.PythonWriter.generate_Lookahead` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_محمول` | `ometa.vm_builder.PythonWriter.generate_Predicate` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_نص_تيمبلات` | `ometa.vm_builder.PythonWriter.generate_StringTemplate` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_نوت` | `ometa.vm_builder.PythonWriter.generate_Not` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_وبتيونال` | `ometa.vm_builder.PythonWriter.generate_Optional` | دالة |
| `وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_ور` | `ometa.vm_builder.PythonWriter.generate_Or` | دالة |
| `وميتا_فم_بويلدير_جرامار_يميتير` | `ometa.vm_builder.GrammarEmitter` | دالة |
| `وميتا_فم_بويلدير_جرامار_يميتير_يميتير_فور_رول` | `ometa.vm_builder.GrammarEmitter.emitterForRule` | دالة |
| `وميتا_فم_بويلدير_يميتير` | `ometa.vm_builder.Emitter` | دالة |
| `وميتا_فم_بويلدير_يميتير_باتش_التالي` | `ometa.vm_builder.Emitter.patchNext` | دالة |
| `وميتا_فم_بويلدير_يميتير_باكباتش` | `ometa.vm_builder.Emitter.backpatch` | دالة |
| `وميتا_فم_بويلدير_يميتير_يميت` | `ometa.vm_builder.Emitter.emit` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير` | `ometa.interp.TrampolinedGrammarInterpreter` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_ابلي` | `ometa.interp.TrampolinedGrammarInterpreter.apply` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_ابلي` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Apply` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_اكتيون` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Action` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_اند` | `ometa.interp.TrampolinedGrammarInterpreter.parse_And` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_بالضبط` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Exactly` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_بيند` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Bind` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_توكين` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Token` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_كثير` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Many` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_كثير_1` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Many1` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_كرر` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Repeat` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_كونسوميد_حسب` | `ometa.interp.TrampolinedGrammarInterpreter.parse_ConsumedBy` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_لابيل` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Label` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_لوكاهيد` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Lookahead` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_محمول` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Predicate` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_نوت` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Not` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_وبتيونال` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Optional` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_ور` | `ometa.interp.TrampolinedGrammarInterpreter.parse_Or` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_رول_انيثينج` | `ometa.interp.TrampolinedGrammarInterpreter.rule_anything` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_رول_ديجيت` | `ometa.interp.TrampolinedGrammarInterpreter.rule_digit` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_رول_ليتير` | `ometa.interp.TrampolinedGrammarInterpreter.rule_letter` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_ريسيف` | `ometa.interp.TrampolinedGrammarInterpreter.receive` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_ضبط_التالي` | `ometa.interp.TrampolinedGrammarInterpreter.setNext` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_نهاية` | `ometa.interp.TrampolinedGrammarInterpreter.end` | دالة |
| `وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_ير` | `ometa.interp.TrampolinedGrammarInterpreter.err` | دالة |
| `وميتا_ينتيرب_جرامار_ينتيربريتير` | `ometa.interp.GrammarInterpreter` | دالة |
| `وميتا_ينتيرب_جرامار_ينتيربريتير_ابلي` | `ometa.interp.GrammarInterpreter.apply` | دالة |
| `وميتا_ينتيرب_ديكومبوس_جرامار` | `ometa.interp.decomposeGrammar` | دالة |
| `وميتا_رونتيم_تيمينج` | `ometa.runtime.TIMING` | ثابت |
| `وميتا_فم_بويلدير_HERE` | `ometa.vm_builder.HERE` | ثابت |
