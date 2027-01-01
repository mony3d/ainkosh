NA=['প্রযোজ্য নয়']
def S(article,title_bn,text_bn,summary_bn,expl,problem,applies,conseq,todo,against,bring,evid,ex,dl,kit,kbn,rel,am='প্রযোজ্য নয়'):
    return dict(article=article,title_bn=title_bn,text_bn=text_bn,summary_bn=summary_bn,explanation_bn=expl,problem_bn=problem,applies_to_bn=applies,consequences_bn=conseq,what_to_do_bn=todo,case_against_you_bn=against,bring_case_bn=bring,evidence_witness_bn=evid,examples_bn=ex,deadlines=dl,keywords_it=kit,keywords_bn=kbn,related=rel,amendments_bn=am)
PMR="""
প্রবাসীর জন্য এর মানে কী:
• "পেশাদার ভ্রাম্যমাণ রেডিও" (PMR, যেমন TETRA বা DMR) ব্যবহার করে ট্যাক্সি-সমবায়, নিরাপত্তা-সংস্থা, বন্দর, বড় কারখানা, পরিবহন-কোম্পানি। আপনি এমন জায়গায় চাকরি করলে কোম্পানির রেডিও কোম্পানির অনুমোদনেই চলে; আপনার আলাদা কিছু লাগে না।
• নিজের কোম্পানির জন্য চাইলে ধারা ১০৭ অনুযায়ী ঘোষণা ও তরঙ্গের আবেদন করুন।"""
HAM="""
প্রবাসীর জন্য এর মানে কী:
• অপেশাদার বেতার (radioamatore, "হ্যাম রেডিও") একটা শখ: ব্যক্তিগত শেখা, অন্য অপেশাদারদের সাথে কথা বলা ও কারিগরি গবেষণা, কোনো আর্থিক লাভ ছাড়া। ইতালিতে বসবাসকারী (residente) যে কেউ, নাগরিকত্ব যা-ই হোক, ১৪ বছর বয়স থেকে পরীক্ষা দিয়ে লাইসেন্স (patente) নিতে পারে।
• বাংলাদেশেও অপেশাদার বেতার আছে (S2 প্রিফিক্স); ইতালি থেকে ইতালির কল-সাইন নিয়ে বাংলাদেশের হ্যামদের সাথে বৈধভাবে কথা বলা যায়।
• কেবল শোনা (গ্রাহক যন্ত্রে অপেশাদার ব্যান্ড শোনা) সবার জন্য স্বাধীন।
• বিপদের সময় (ভূমিকম্প, বন্যা) অপেশাদার বেতার-স্বেচ্ছাসেবীরা নাগরিক সুরক্ষায় সাহায্য করেন (ধারা ১৪১)।"""
def P(a,t,tx,sm,pts,todo,ex,kit,kbn,rel,am='প্রযোজ্য নয়',dl=NA,tail=PMR,applies='পেশাদার রেডিও-ব্যবহারকারী কোম্পানি, মন্ত্রণালয়।',against=None,bring=NA,conseq='অনুমোদনের শর্ত না মানলে ধারা ১০২-১০৩ অনুযায়ী জরিমানা, স্থগিত বা বাতিল।'):
    return S(a,t,tx,sm,"এটা কী:\n"+pts+"\n"+tail,'বেতার-সেবার কারিগরি ও প্রশাসনিক নিয়ম।',applies,conseq,todo,against or ['লঙ্ঘনের নোটিস এলে ৩০ দিনে লিখিত বক্তব্য দিন (আইন ৬৮৯/১৯৮১); প্রশাসনিক আদেশের বিরুদ্ধে ৬০ দিনে TAR-এ আপিল।'],bring,'অনুমোদন বা লাইসেন্সের কাগজ, মন্ত্রণালয়ের চিঠি, পরিশোধের রসিদ।',ex,dl,kit,kbn,rel,am)
HAPP='অপেশাদার বেতার-চালক (রেডিও-অ্যামেচার), মন্ত্রণালয়।'
