"""مولّد تلقائياً — مكتبة parsley لـ APL.

مكتبة ometa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ometa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARSLEY_FUNCS = {
    "وميتا_بروتوكول_بارسير_بروتوكول": "ometa.protocol.ParserProtocol",
    "وميتا_بروتوكول_بارسير_بروتوكول_بيانات_ريسيفيد": "ometa.protocol.ParserProtocol.dataReceived",
    "وميتا_بروتوكول_بارسير_بروتوكول_كونيكتيون_لوست": "ometa.protocol.ParserProtocol.connectionLost",
    "وميتا_بروتوكول_بارسير_بروتوكول_كونيكتيون_ماد": "ometa.protocol.ParserProtocol.connectionMade",
    "وميتا_بويلدير_اكتب_بيثون": "ometa.builder.writePython",
    "وميتا_بويلدير_بيثون_وريتير": "ometa.builder.PythonWriter",
    "وميتا_بويلدير_بيثون_وريتير_اوتبوت": "ometa.builder.PythonWriter.output",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_ابلي": "ometa.builder.PythonWriter.generate_Apply",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_اكتيون": "ometa.builder.PythonWriter.generate_Action",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_اند": "ometa.builder.PythonWriter.generate_And",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_بالضبط": "ometa.builder.PythonWriter.generate_Exactly",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_بيثون": "ometa.builder.PythonWriter.generate_Python",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_بيند": "ometa.builder.PythonWriter.generate_Bind",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_توكين": "ometa.builder.PythonWriter.generate_Token",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_تيرم_باتيرن": "ometa.builder.PythonWriter.generate_TermPattern",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_جرامار": "ometa.builder.PythonWriter.generate_Grammar",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_رول": "ometa.builder.PythonWriter.generate_Rule",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_فوريجن_ابلي": "ometa.builder.PythonWriter.generate_ForeignApply",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_قائمة": "ometa.builder.PythonWriter.generate_List",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_كثير": "ometa.builder.PythonWriter.generate_Many",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_كثير_1": "ometa.builder.PythonWriter.generate_Many1",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_كرر": "ometa.builder.PythonWriter.generate_Repeat",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_كونسوميد_حسب": "ometa.builder.PythonWriter.generate_ConsumedBy",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_لابيل": "ometa.builder.PythonWriter.generate_Label",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_لوكاهيد": "ometa.builder.PythonWriter.generate_Lookahead",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_محمول": "ometa.builder.PythonWriter.generate_Predicate",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_نص_تيمبلات": "ometa.builder.PythonWriter.generate_StringTemplate",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_نوت": "ometa.builder.PythonWriter.generate_Not",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_وبتيونال": "ometa.builder.PythonWriter.generate_Optional",
    "وميتا_بويلدير_بيثون_وريتير_جينيرات_ور": "ometa.builder.PythonWriter.generate_Or",
    "وميتا_بويلدير_بيثون_وريتير_كومبيل_بيثون_يكسبر": "ometa.builder.PythonWriter.compilePythonExpr",
    "وميتا_بويلدير_تيرم_اكتيون_بيثون_وريتير": "ometa.builder.TermActionPythonWriter",
    "وميتا_بويلدير_تيرم_اكتيون_بيثون_وريتير_جينيرات_اكتيون": "ometa.builder.TermActionPythonWriter.generate_Action",
    "وميتا_بويلدير_تيرم_اكتيون_بيثون_وريتير_جينيرات_بيثون": "ometa.builder.TermActionPythonWriter.generate_Python",
    "وميتا_بويلدير_تيرم_اكتيون_بيثون_وريتير_جينيرات_محمول": "ometa.builder.TermActionPythonWriter.generate_Predicate",
    "وميتا_بويلدير_جينيراتيد_كود_لودير": "ometa.builder.GeneratedCodeLoader",
    "وميتا_بويلدير_جينيراتيد_كود_لودير_جلب_ساورك": "ometa.builder.GeneratedCodeLoader.get_source",
    "وميتا_بويلدير_مودول_فروم_جرامار": "ometa.builder.moduleFromGrammar",
    "وميتا_بويلدير_نص_وريتير": "ometa.builder.TextWriter",
    "وميتا_بويلدير_نص_وريتير_وريتيلن": "ometa.builder.TextWriter.writeln",
    "وميتا_بويلدير_نص_وريتير_يندينت": "ometa.builder.TextWriter.indent",
    "وميتا_توب_ترامبولينيد_بارسير": "ometa.tube.TrampolinedParser",
    "وميتا_توب_ترامبولينيد_بارسير_ريسيف": "ometa.tube.TrampolinedParser.receive",
    "وميتا_جرامار_تيرم_O_ميتا": "ometa.grammar.TermOMeta",
    "وميتا_جرامار_تيرم_O_ميتا_اكتب_تيرم": "ometa.grammar.TermOMeta.writeTerm",
    "وميتا_جرامار_تيرم_O_ميتا_رول_تيرم": "ometa.grammar.TermOMeta.rule_term",
    "وميتا_جرامار_تيرم_O_ميتا_رول_تيرم_ارجليست": "ometa.grammar.TermOMeta.rule_term_arglist",
    "وميتا_جرامار_تيرم_O_ميتا_ماك_جرامار": "ometa.grammar.TermOMeta.makeGrammar",
    "وميتا_جرامار_حمّل_جرامار": "ometa.grammar.loadGrammar",
    "وميتا_رونتيم_EOF_خطأ": "ometa.runtime.EOFError",
    "وميتا_رونتيم_O_ميتا_أساس": "ometa.runtime.OMetaBase",
    "وميتا_رونتيم_O_ميتا_أساس_ابلي": "ometa.runtime.OMetaBase.apply",
    "وميتا_رونتيم_O_ميتا_أساس_بالضبط": "ometa.runtime.OMetaBase.exactly",
    "وميتا_رونتيم_O_ميتا_أساس_بريد": "ometa.runtime.OMetaBase.pred",
    "وميتا_رونتيم_O_ميتا_أساس_توكين": "ometa.runtime.OMetaBase.token",
    "وميتا_رونتيم_O_ميتا_أساس_ديجيت": "ometa.runtime.OMetaBase.digit",
    "وميتا_رونتيم_O_ميتا_أساس_رول_انيثينج": "ometa.runtime.OMetaBase.rule_anything",
    "وميتا_رونتيم_O_ميتا_أساس_رول_بالضبط": "ometa.runtime.OMetaBase.rule_exactly",
    "وميتا_رونتيم_O_ميتا_أساس_رول_توكين": "ometa.runtime.OMetaBase.rule_token",
    "وميتا_رونتيم_O_ميتا_أساس_رول_ديجيت": "ometa.runtime.OMetaBase.rule_digit",
    "وميتا_رونتيم_O_ميتا_أساس_رول_سباسيس": "ometa.runtime.OMetaBase.rule_spaces",
    "وميتا_رونتيم_O_ميتا_أساس_رول_ليتير": "ometa.runtime.OMetaBase.rule_letter",
    "وميتا_رونتيم_O_ميتا_أساس_رول_ليتير_ور_ديجيت": "ometa.runtime.OMetaBase.rule_letterOrDigit",
    "وميتا_رونتيم_O_ميتا_أساس_رول_نهاية": "ometa.runtime.OMetaBase.rule_end",
    "وميتا_رونتيم_O_ميتا_أساس_رول_وس": "ometa.runtime.OMetaBase.rule_ws",
    "وميتا_رونتيم_O_ميتا_أساس_سترينجتيمبلات": "ometa.runtime.OMetaBase.stringtemplate",
    "وميتا_رونتيم_O_ميتا_أساس_سوبير_ابلي": "ometa.runtime.OMetaBase.superApply",
    "وميتا_رونتيم_O_ميتا_أساس_فوريجن_ابلي": "ometa.runtime.OMetaBase.foreignApply",
    "وميتا_رونتيم_O_ميتا_أساس_كثير": "ometa.runtime.OMetaBase.many",
    "وميتا_رونتيم_O_ميتا_أساس_كرر": "ometa.runtime.OMetaBase.repeat",
    "وميتا_رونتيم_O_ميتا_أساس_كونسوميدبي": "ometa.runtime.OMetaBase.consumedby",
    "وميتا_رونتيم_O_ميتا_أساس_كونسيدير_خطأ": "ometa.runtime.OMetaBase.considerError",
    "وميتا_رونتيم_O_ميتا_أساس_لابيل": "ometa.runtime.OMetaBase.label",
    "وميتا_رونتيم_O_ميتا_أساس_لوكاهيد": "ometa.runtime.OMetaBase.lookahead",
    "وميتا_رونتيم_O_ميتا_أساس_ليتير": "ometa.runtime.OMetaBase.letter",
    "وميتا_رونتيم_O_ميتا_أساس_ليتير_ور_ديجيت": "ometa.runtime.OMetaBase.letterOrDigit",
    "وميتا_رونتيم_O_ميتا_أساس_ليستباتيرن": "ometa.runtime.OMetaBase.listpattern",
    "وميتا_رونتيم_O_ميتا_أساس_نهاية": "ometa.runtime.OMetaBase.end",
    "وميتا_رونتيم_O_ميتا_أساس_يت_وهيتيسباك": "ometa.runtime.OMetaBase.eatWhitespace",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس": "ometa.runtime.OMetaGrammarBase",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_ابليكاتيون_ارجس": "ometa.runtime.OMetaGrammarBase.applicationArgs",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_بارس_جرامار": "ometa.runtime.OMetaGrammarBase.parseGrammar",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_بدء_سبان": "ometa.runtime.OMetaGrammarBase.startSpan",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_بيثون_يكسبر": "ometa.runtime.OMetaGrammarBase.pythonExpr",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_جلب_سبان": "ometa.runtime.OMetaGrammarBase.getSpan",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_رول_سباسيس": "ometa.runtime.OMetaGrammarBase.rule_spaces",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_رول_قيمة_يكسبر": "ometa.runtime.OMetaGrammarBase.ruleValueExpr",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_سيمانتيك_اكتيون_يكسبر": "ometa.runtime.OMetaGrammarBase.semanticActionExpr",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_سيمانتيك_محمول_يكسبر": "ometa.runtime.OMetaGrammarBase.semanticPredicateExpr",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_ماك_جرامار": "ometa.runtime.OMetaGrammarBase.makeGrammar",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_هل_تري": "ometa.runtime.OMetaGrammarBase.isTree",
    "وميتا_رونتيم_O_ميتا_جرامار_أساس_يت_وهيتيسباك": "ometa.runtime.OMetaGrammarBase.eatWhitespace",
    "وميتا_رونتيم_اربط_يرورس": "ometa.runtime.joinErrors",
    "وميتا_رونتيم_ارج_ينبوت": "ometa.runtime.ArgInput",
    "وميتا_رونتيم_ارج_ينبوت_ادفانك_حسب": "ometa.runtime.ArgInput.advanceBy",
    "وميتا_رونتيم_ارج_ينبوت_جلب_ميمو": "ometa.runtime.ArgInput.getMemo",
    "وميتا_رونتيم_ارج_ينبوت_ذيل": "ometa.runtime.ArgInput.tail",
    "وميتا_رونتيم_ارج_ينبوت_رأس": "ometa.runtime.ArgInput.head",
    "وميتا_رونتيم_ارج_ينبوت_شريحة": "ometa.runtime.ArgInput.slice",
    "وميتا_رونتيم_ارج_ينبوت_ضبط_ميمو": "ometa.runtime.ArgInput.setMemo",
    "وميتا_رونتيم_ارج_ينبوت_نول_خطأ": "ometa.runtime.ArgInput.nullError",
    "وميتا_رونتيم_بارس_خطأ": "ometa.runtime.ParseError",
    "وميتا_رونتيم_بارس_خطأ_فورمات_خطأ": "ometa.runtime.ParseError.formatError",
    "وميتا_رونتيم_بارس_خطأ_فورمات_ريسون": "ometa.runtime.ParseError.formatReason",
    "وميتا_رونتيم_بارس_خطأ_ميرج_ويث": "ometa.runtime.ParseError.mergeWith",
    "وميتا_رونتيم_بارس_خطأ_ويث_ميساج": "ometa.runtime.ParseError.withMessage",
    "وميتا_رونتيم_تري_ترانسفورمير_أساس": "ometa.runtime.TreeTransformerBase",
    "وميتا_رونتيم_تري_ترانسفورمير_أساس_بالضبط": "ometa.runtime.TreeTransformerBase.exactly",
    "وميتا_رونتيم_تري_ترانسفورمير_أساس_ترانسفورم": "ometa.runtime.TreeTransformerBase.transform",
    "وميتا_رونتيم_تري_ترانسفورمير_أساس_تيرمباتيرن": "ometa.runtime.TreeTransformerBase.termpattern",
    "وميتا_رونتيم_تري_ترانسفورمير_أساس_رول_بالضبط": "ometa.runtime.TreeTransformerBase.rule_exactly",
    "وميتا_رونتيم_تري_ترانسفورمير_أساس_رول_ترانسفورم": "ometa.runtime.TreeTransformerBase.rule_transform",
    "وميتا_رونتيم_تري_ترانسفورمير_أساس_رول_نول": "ometa.runtime.TreeTransformerBase.rule_null",
    "وميتا_رونتيم_تري_ترانسفورمير_أساس_رول_ونكنون_تيرم": "ometa.runtime.TreeTransformerBase.rule_unknown_term",
    "وميتا_رونتيم_تشاراكتير": "ometa.runtime.character",
    "وميتا_رونتيم_ورابيد_قيمة_ينبوت_تدفق": "ometa.runtime.WrappedValueInputStream",
    "وميتا_رونتيم_ورابيد_قيمة_ينبوت_تدفق_ادفانك_حسب": "ometa.runtime.WrappedValueInputStream.advanceBy",
    "وميتا_رونتيم_ورابيد_قيمة_ينبوت_تدفق_ذيل": "ometa.runtime.WrappedValueInputStream.tail",
    "وميتا_رونتيم_ورابيد_قيمة_ينبوت_تدفق_رأس": "ometa.runtime.WrappedValueInputStream.head",
    "وميتا_رونتيم_ورابيد_قيمة_ينبوت_تدفق_شريحة": "ometa.runtime.WrappedValueInputStream.slice",
    "وميتا_رونتيم_ونيكود_تشاراكتير": "ometa.runtime.unicodeCharacter",
    "وميتا_رونتيم_يسار_ريكورسيون": "ometa.runtime.LeftRecursion",
    "وميتا_رونتيم_يكسبيكتيد": "ometa.runtime.expected",
    "وميتا_رونتيم_ينبوت_تدفق": "ometa.runtime.InputStream",
    "وميتا_رونتيم_ينبوت_تدفق_ادفانك_حسب": "ometa.runtime.InputStream.advanceBy",
    "وميتا_رونتيم_ينبوت_تدفق_بريف": "ometa.runtime.InputStream.prev",
    "وميتا_رونتيم_ينبوت_تدفق_جلب_ميمو": "ometa.runtime.InputStream.getMemo",
    "وميتا_رونتيم_ينبوت_تدفق_ذيل": "ometa.runtime.InputStream.tail",
    "وميتا_رونتيم_ينبوت_تدفق_رأس": "ometa.runtime.InputStream.head",
    "وميتا_رونتيم_ينبوت_تدفق_شريحة": "ometa.runtime.InputStream.slice",
    "وميتا_رونتيم_ينبوت_تدفق_ضبط_ميمو": "ometa.runtime.InputStream.setMemo",
    "وميتا_رونتيم_ينبوت_تدفق_فروم_ملف": "ometa.runtime.InputStream.fromFile",
    "وميتا_رونتيم_ينبوت_تدفق_فروم_نص": "ometa.runtime.InputStream.fromText",
    "وميتا_رونتيم_ينبوت_تدفق_فروم_يتيرابل": "ometa.runtime.InputStream.fromIterable",
    "وميتا_رونتيم_ينبوت_تدفق_نول_خطأ": "ometa.runtime.InputStream.nullError",
    "وميتا_رونتيم_يوف": "ometa.runtime.eof",
    "وميتا_فم_بويلدير_اكتب_بيتيكود": "ometa.vm_builder.writeBytecode",
    "وميتا_فم_بويلدير_اكتب_بيتيكود_جرامار": "ometa.vm_builder.writeBytecodeGrammar",
    "وميتا_فم_بويلدير_اكتب_بيتيكود_رول": "ometa.vm_builder.writeBytecodeRule",
    "وميتا_فم_بويلدير_بيتيكود_إلى_بيثون": "ometa.vm_builder.bytecodeToPython",
    "وميتا_فم_بويلدير_بيثون_وريتير": "ometa.vm_builder.PythonWriter",
    "وميتا_فم_بويلدير_بيثون_وريتير_اوتبوت": "ometa.vm_builder.PythonWriter.output",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_ابلي": "ometa.vm_builder.PythonWriter.generate_Apply",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_اكتيون": "ometa.vm_builder.PythonWriter.generate_Action",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_اند": "ometa.vm_builder.PythonWriter.generate_And",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_بالضبط": "ometa.vm_builder.PythonWriter.generate_Exactly",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_بيثون": "ometa.vm_builder.PythonWriter.generate_Python",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_بيند": "ometa.vm_builder.PythonWriter.generate_Bind",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_توكين": "ometa.vm_builder.PythonWriter.generate_Token",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_تيرم_باتيرن": "ometa.vm_builder.PythonWriter.generate_TermPattern",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_جرامار": "ometa.vm_builder.PythonWriter.generate_Grammar",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_رول": "ometa.vm_builder.PythonWriter.generate_Rule",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_فوريجن_ابلي": "ometa.vm_builder.PythonWriter.generate_ForeignApply",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_قائمة": "ometa.vm_builder.PythonWriter.generate_List",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_كثير": "ometa.vm_builder.PythonWriter.generate_Many",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_كثير_1": "ometa.vm_builder.PythonWriter.generate_Many1",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_كرر": "ometa.vm_builder.PythonWriter.generate_Repeat",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_كونسوميد_حسب": "ometa.vm_builder.PythonWriter.generate_ConsumedBy",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_لوكاهيد": "ometa.vm_builder.PythonWriter.generate_Lookahead",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_محمول": "ometa.vm_builder.PythonWriter.generate_Predicate",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_نص_تيمبلات": "ometa.vm_builder.PythonWriter.generate_StringTemplate",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_نوت": "ometa.vm_builder.PythonWriter.generate_Not",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_وبتيونال": "ometa.vm_builder.PythonWriter.generate_Optional",
    "وميتا_فم_بويلدير_بيثون_وريتير_جينيرات_ور": "ometa.vm_builder.PythonWriter.generate_Or",
    "وميتا_فم_بويلدير_جرامار_يميتير": "ometa.vm_builder.GrammarEmitter",
    "وميتا_فم_بويلدير_جرامار_يميتير_يميتير_فور_رول": "ometa.vm_builder.GrammarEmitter.emitterForRule",
    "وميتا_فم_بويلدير_يميتير": "ometa.vm_builder.Emitter",
    "وميتا_فم_بويلدير_يميتير_باتش_التالي": "ometa.vm_builder.Emitter.patchNext",
    "وميتا_فم_بويلدير_يميتير_باكباتش": "ometa.vm_builder.Emitter.backpatch",
    "وميتا_فم_بويلدير_يميتير_يميت": "ometa.vm_builder.Emitter.emit",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير": "ometa.interp.TrampolinedGrammarInterpreter",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_ابلي": "ometa.interp.TrampolinedGrammarInterpreter.apply",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_ابلي": "ometa.interp.TrampolinedGrammarInterpreter.parse_Apply",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_اكتيون": "ometa.interp.TrampolinedGrammarInterpreter.parse_Action",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_اند": "ometa.interp.TrampolinedGrammarInterpreter.parse_And",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_بالضبط": "ometa.interp.TrampolinedGrammarInterpreter.parse_Exactly",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_بيند": "ometa.interp.TrampolinedGrammarInterpreter.parse_Bind",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_توكين": "ometa.interp.TrampolinedGrammarInterpreter.parse_Token",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_كثير": "ometa.interp.TrampolinedGrammarInterpreter.parse_Many",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_كثير_1": "ometa.interp.TrampolinedGrammarInterpreter.parse_Many1",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_كرر": "ometa.interp.TrampolinedGrammarInterpreter.parse_Repeat",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_كونسوميد_حسب": "ometa.interp.TrampolinedGrammarInterpreter.parse_ConsumedBy",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_لابيل": "ometa.interp.TrampolinedGrammarInterpreter.parse_Label",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_لوكاهيد": "ometa.interp.TrampolinedGrammarInterpreter.parse_Lookahead",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_محمول": "ometa.interp.TrampolinedGrammarInterpreter.parse_Predicate",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_نوت": "ometa.interp.TrampolinedGrammarInterpreter.parse_Not",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_وبتيونال": "ometa.interp.TrampolinedGrammarInterpreter.parse_Optional",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_بارس_ور": "ometa.interp.TrampolinedGrammarInterpreter.parse_Or",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_رول_انيثينج": "ometa.interp.TrampolinedGrammarInterpreter.rule_anything",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_رول_ديجيت": "ometa.interp.TrampolinedGrammarInterpreter.rule_digit",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_رول_ليتير": "ometa.interp.TrampolinedGrammarInterpreter.rule_letter",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_ريسيف": "ometa.interp.TrampolinedGrammarInterpreter.receive",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_ضبط_التالي": "ometa.interp.TrampolinedGrammarInterpreter.setNext",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_نهاية": "ometa.interp.TrampolinedGrammarInterpreter.end",
    "وميتا_ينتيرب_ترامبولينيد_جرامار_ينتيربريتير_ير": "ometa.interp.TrampolinedGrammarInterpreter.err",
    "وميتا_ينتيرب_جرامار_ينتيربريتير": "ometa.interp.GrammarInterpreter",
    "وميتا_ينتيرب_جرامار_ينتيربريتير_ابلي": "ometa.interp.GrammarInterpreter.apply",
    "وميتا_ينتيرب_ديكومبوس_جرامار": "ometa.interp.decomposeGrammar",
}

PARSLEY_CONSTS = {
    "وميتا_رونتيم_تيمينج": "ometa.runtime.TIMING",
    "وميتا_فم_بويلدير_HERE": "ometa.vm_builder.HERE",
}

IMPORT_MODULES = ['ometa', 'ometa.builder', 'ometa.grammar', 'ometa.interp', 'ometa.protocol', 'ometa.runtime', 'ometa.tube', 'ometa.vm_builder']
IMPORT_CHECK = r"(?<![\w.])(?:ometa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARSLEY_HELP = [
    "# parsley - مكتبة ometa للغة APL",
]

_PARSLEY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parsley_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARSLEY_CONSTS:
        return PARSLEY_CONSTS[word]
    if word in PARSLEY_FUNCS:
        return PARSLEY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARSLEY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARSLEY_TOKEN.sub(_parsley_replace, text)
