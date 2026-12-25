সম্পূর্ণ Member auto-result sync আপডেট

নতুন আচরণ:
১) Admin-এর “সাবমিটের পর অটোমেটিক ফলাফল পাঠানো” সেটিং ON থাকলে পরীক্ষা সাবমিটের পর Member App Firebase settings পড়ে নিজের ফলাফল প্রকাশিত ফলাফল নোডে পাঠানোর চেষ্টা করে।
২) Admin-এর সেটিং OFF থাকলে ফলাফল স্বয়ংক্রিয়ভাবে পাঠানো হয় না; Admin ম্যানুয়ালি প্রকাশ করলে Member App-এর ফলাফল পেজে দেখা যাবে।
৩) Admin শেয়ার করলে নির্বাচিত সদস্যের প্রকাশিত ফলাফল পেজে শেয়ার করা রিপোর্ট দেখা যাবে।
৪) আগে থেকে থাকা লোকাল ফলাফল সংরক্ষণ ও Admin-এ memberExamResults সিঙ্ক অপরিবর্তিত রাখা হয়েছে।

গুরুত্বপূর্ণ:
- Admin ও Member—দুই অ্যাপ একই Firebase project/database ব্যবহার করতে হবে।
- Firebase Database Rules যদি Member-কে নিজের publishedExamResults সদস্য-নোডে লিখতে না দেয়, তাহলে Member-এর তাৎক্ষণিক auto-publish ব্যর্থ হতে পারে। নিরাপদ নিয়ম বা server-side publisher প্রয়োজন। Admin App অনলাইনে খোলা থাকলে তার auto-publish listener নতুন জমা ফলাফল প্রকাশ করার চেষ্টা করবে।

ফলাফল আর্কাইভ ও নেভিগেশন মেরামত (২০২৬-১২-০৫)
১) অ্যাপ চালু হলে সরাসরি পরীক্ষা/Home পেজ খোলে; ফলাফল পেজে অটো-রাউট হয় না।
২) ফলাফল Navigation চাপলে সব লোকাল সংরক্ষিত ফলাফল দেখা যায়; Admin-এর auto-publish flag OFF থাকলেও নিজের ডিভাইসে সংরক্ষিত ফলাফল লুকানো হয় না। Firebase থেকে প্রকাশিত/সিঙ্ক হওয়া ফলাফল আগের ডেটা কাঠামো অনুযায়ী যুক্ত হয়।
৩) নতুন ফলাফল তারিখ অনুযায়ী সবার উপরে থাকে; পুরোনো ফলাফল মুছে বা প্রতিস্থাপিত হয় না। একই ID-এর ফলাফল ডুপ্লিকেট না করে আপডেট করা হয়।
৪) ফলাফলের কার্ডে চাপলে বিস্তারিত পেজ খোলে; Back চাপলে প্রথমে বিস্তারিত তালিকায় এবং তালিকা থেকে Home/পরীক্ষা পেজে ফেরা যায়।
৫) LocalStorage-এর বিদ্যমান ফলাফল আর্কাইভ অক্ষত রাখা হয়েছে এবং নতুন ফলাফলের অতিরিক্ত IndexedDB কপি রাখা হয়। IndexedDB কপি পাওয়া গেলে ফলাফল পেজ খোলার সময় লোকাল আর্কাইভে পুনরুদ্ধার/মার্জ হয়।
৬) অ্যাপ চালুর সময় LocalStorage, SessionStorage বা IndexedDB ডেটাবেস মুছে ফেলার হার্ড-রিসেট সরানো হয়েছে।
৭) Service Worker cache version v8 থেকে v9 করা হয়েছে, যাতে আপডেটেড অ্যাপ shell লোড হয়।

পরীক্ষার সীমা: HTML-এর ১২টি inline JavaScript block এবং sw.js Node syntax check-এ PASS করেছে। ZIP-এর সোর্স/ফাইল কাঠামো যাচাই করা হয়েছে; বাস্তব Android ডিভাইস, Firebase live database, push notification ও সব পেজের end-to-end interaction এই পরিবেশে সম্পূর্ণভাবে পরীক্ষা করা সম্ভব হয়নি।


V36 রেজাল্ট আপডেট:
- রেজাল্ট ট্যাবের প্রতিটি পরীক্ষার ফাইল ক্লিক করলে ওই ফাইলের সব পরীক্ষার আলাদা ফলাফল কার্ড দেখা যায়।
- প্রতিটি কার্ডে সময়, মোট প্রশ্ন, সঠিক, ভুল, দাগানো ও দাগানো হয়নি সংখ্যা এবং প্রশ্ন নম্বরের তালিকা থাকে।
- প্রশ্ন দেখুন পেজে বোর্ড, উদ্দীপক, প্রশ্ন, অপশন, সঠিক উত্তর, সংক্ষিপ্ত ব্যাখ্যা ও উত্তর-অবস্থা দেখা যায়।
- প্রতিটি পরীক্ষার আর্কাইভ আলাদা রাখা হয়েছে; বিদ্যমান localStorage/IndexedDB ফলাফল আর্কাইভ ও অন্যান্য অ্যাপ ফিচার অপরিবর্তিত।


V37 Result UI repair:
- Result file cards now match the existing Exam page card layout and styling.
- Removed the explanatory subtitle and the long empty-state sentence from the result pages.
- Kept the original exam submit/save implementation unchanged so the Submit confirmation and save flow remain intact.
- Improved result-history subject ID matching and attempt numbering.

V38 correction: return is handled by the existing closeQuizPage() navigation so the app's original exam-file page remains the parent page.
