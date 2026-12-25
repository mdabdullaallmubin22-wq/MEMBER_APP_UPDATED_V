ABDULLA QUIZ APP — Member App

এই প্যাকেজে Member App-এর মূল স্ক্যান/প্রশ্ন তৈরির কোড ও বিদ্যমান পরীক্ষার ফিচার রাখা হয়েছে।
সদস্যের নাম ও Device ID স্থানীয়ভাবে সংরক্ষিত হয় এবং Firebase Realtime Database-এর porikkha/members/<DeviceID> নোডে সদস্যের তথ্য নিবন্ধিত হয়।
Admin-এর Block, Scan, Chat ও Exam permission পরিবর্তন Member App-এ Firebase listener দিয়ে পড়া হয়। নতুন সদস্যের permission ডিফল্টভাবে OFF।

গুরুত্বপূর্ণ:
১) Firebase Realtime Database Rules-এ সদস্য ও অ্যাডমিনের read/write অনুমতি সঠিকভাবে সুরক্ষিত করতে হবে। ক্লায়েন্টের UI-তে Block দেখানো একা নিরাপত্তা নিশ্চয়তা নয়।
২) Firebase সংযোগ না থাকলে সদস্যের নাম/Device ID শুধু ওই ডিভাইসের localStorage-এ থাকবে; Admin-এ দেখা যাবে না।
৩) স্ক্যান/AI ও পরীক্ষা ফিচার আগের মতোই মূল Member App-এ রয়েছে।
৪) বাস্তব Firebase project-এ Rules ও একাধিক ডিভাইসে পরীক্ষা না করে production-এ প্রকাশ করবেন না।

চালু করতে index.html ও একই ফোল্ডারের assets/manifest/service worker ফাইল একসঙ্গে host করুন।
