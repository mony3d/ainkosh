NA=['প্রযোজ্য নয়']
def S(article,title_bn,text_bn,summary_bn,expl,problem,applies,conseq,todo,against,bring,evid,ex,dl,kit,kbn,rel,am='প্রযোজ্য নয়'):
    return dict(article=article,title_bn=title_bn,text_bn=text_bn,summary_bn=summary_bn,explanation_bn=expl,problem_bn=problem,applies_to_bn=applies,consequences_bn=conseq,what_to_do_bn=todo,case_against_you_bn=against,bring_case_bn=bring,evidence_witness_bn=evid,examples_bn=ex,deadlines=dl,keywords_it=kit,keywords_bn=kbn,related=rel,amendments_bn=am)
MAR="""
প্রবাসীর জন্য এর মানে কী:
• ইতালির বাণিজ্যিক জাহাজ, ফেরি বা মাছ-ধরার নৌকায় কাজ করা প্রবাসী নাবিকদের জন্য: জাহাজের বেতার-যন্ত্র (VHF, GMDSS, EPIRB) জীবন রক্ষার জন্য বাধ্যতামূলক; এগুলো চালাতে মন্ত্রণালয়ের বেতার-চালকের সনদ লাগে।
• সমুদ্রে বিপদে VHF চ্যানেল ১৬-এ "MAYDAY" বলুন, বা কোস্টগার্ডের জরুরি নম্বর ১৫৩০-এ ফোন করুন।"""
def M(a,t,tx,sm,pts,todo,ex,kit,kbn,rel,am='প্রযোজ্য নয়',dl=NA,against=None,bring=NA,conseq='নিয়ম না মানলে মন্ত্রণালয় বা বন্দর-কর্তৃপক্ষের শাস্তি এবং জাহাজের যাত্রা আটকে যেতে পারে।',applies='জাহাজ-মালিক (armatore), কমান্ডার, নাবিক, মন্ত্রণালয়, পরিবহন মন্ত্রণালয়।',tail=MAR):
    return S(a,t,tx,sm,"এটা কী:\n"+pts+"\n"+tail,'জাহাজ ও রাষ্ট্রীয় বেতার-সেবার নিয়ম।',applies,conseq,todo,against or ['শাস্তির নোটিস এলে ৩০ দিনে লিখিত বক্তব্য দিন; প্রশাসনিক আদেশের বিরুদ্ধে ৬০ দিনে TAR-এ আপিল।'],bring,'জাহাজের বেতার-সনদ, পরীক্ষণ-প্রতিবেদন, লগবুক, চালকের সনদ।',ex,dl,kit,kbn,rel,am)
