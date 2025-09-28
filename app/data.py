def get_materials():
    """
    Returns a dictionary of all course materials.
    This structure is designed to be easily migrated to a database later.
    """
    data = {
        "dasar": {
            "title": "Keterampilan Dasar",
            "description": "Mulai dari nol dengan materi paling dasar.",
            "icon_class": "bi-mic",
            "materials": [
                {
                    "type": "video",
                    "title": "Materi 1: Mengatasi Gugup",
                    "content": {
                        "url": "videos/dasar/1.mp4",
                        "description": "Video ini membahas penyebab umum dari rasa gugup dan memberikan tips praktis untuk merasa lebih tenang dan percaya diri."
                    }
                },
                {
                    "type": "text",
                    "title": "Materi 2: Poin Kunci Percaya Diri",
                    "content": {
                        "body": "Percaya diri adalah fondasi. Ingatlah tiga hal ini: 1) Kenali audiens Anda, 2) Kuasai materi Anda, dan 3) Posisikan tubuh Anda dengan tegap. Postur yang baik dapat meningkatkan perasaan percaya diri secara instan.",
                        "iframe_url": ""
                    }
                },
                {
                    "type": "exercise",
                    "title": "Materi 3: Latihan Pernapasan",
                    "content": {
                        "prompt": "Mari praktikkan teknik pernapasan 4-7-8 untuk menenangkan diri. Tarik napas selama 4 detik, tahan selama 7 detik, dan hembuskan perlahan selama 8 detik. Ulangi 5 kali.",
                        "action_url": "#"
                    }
                },
                {
                    "type": "text",
                    "title": "Materi 4: Bahasa Tubuh yang Efektif",
                    "content": {
                        "body": "Bahasa tubuh Anda berbicara lebih keras daripada kata-kata. Jaga kontak mata, gunakan gestur tangan yang terbuka, dan hindari menyilangkan tangan. Senyum tulus juga dapat membuat audiens lebih reseptif.",
                        "iframe_url": ""
                    }
                },
                {
                    "type": "video",
                    "title": "Materi 5: Teknik Vokal Dasar",
                    "content": {
                        "url": "videos/dasar/dummy.mp4",
                        "description": "Video ini akan memandu Anda melalui latihan artikulasi, intonasi, dan volume agar suara Anda terdengar jelas dan menarik."
                    }
                },
                {
                    "type": "multivideo",
                    "title": "Materi 6: Membedah Struktur Pidato",
                    "content": {
                        "videos": [
                            {
                                "url": "videos/dasar/dummy.mp4",
                                "description": "Bagian 1: Pembukaan yang Menarik Perhatian. Pelajari cara membuka pidato yang langsung memikat audiens Anda."
                            },
                            {
                                "url": "videos/dasar/dummy.mp4",
                                "description": "Bagian 2: Menyusun Isi Pidato yang Logis. Pastikan pesan utama Anda tersampaikan dengan jelas dan terstruktur."
                            },
                            {
                                "url": "videos/dasar/dummy.mp4",
                                "description": "Bagian 3: Penutupan yang Berkesan. Akhiri pidato Anda dengan cara yang membuat audiens terus mengingat pesan Anda."
                            }
                        ],
                        "main_description": "Sebuah pidato yang hebat memiliki struktur yang kokoh. Seri video ini akan membedah setiap bagiannya."
                    }
                },
                {
                    "type": "text",
                    "title": "Materi 7: Mengenal Audiens Anda",
                    "content": {
                        "body": "Sebelum berbicara, luangkan waktu untuk memahami siapa audiens Anda. Apa yang mereka ketahui? Apa yang ingin mereka dengar? Menyesuaikan pesan Anda dengan audiens adalah kunci untuk menjadi pembicara yang efektif.",
                        "iframe_url": ""
                    }
                },
                {
                    "type": "exercise",
                    "title": "Materi 8: Latihan Kontak Mata",
                    "content": {
                        "prompt": "Ajak seorang teman atau berlatih di depan cermin. Cobalah untuk mempertahankan kontak mata selama 5-10 detik setiap kali. Tujuannya adalah terlihat alami dan terhubung, bukan menatap.",
                        "action_url": "#"
                    }
                }
            ]
        },
        "menengah": {
            "title": "Keterampilan Menengah",
            "description": "Tingkatkan kepercayaan diri dengan skenario yang lebih kompleks.",
            "icon_class": "bi-graph-up-arrow",
            "materials": [
                {
                    "type": "video",
                    "title": "Materi 1: Teknik Bercerita (Storytelling)",
                    "content": {
                        "url": "videos/menengah/dummy.mp4",
                        "description": "Pelajari cara menyusun cerita yang menarik untuk membuat pesan Anda lebih mudah diingat dan berdampak."
                    }
                },
                {
                    "type": "text",
                    "title": "Materi 2: Struktur Argumen (ARE)",
                    "content": {
                        "body": "Setiap argumen yang kuat terdiri dari tiga bagian: Assertion (pernyataan), Reasoning (alasan), dan Evidence (bukti). Kuasai ketiganya untuk meyakinkan lawan bicara.",
                        "iframe_url": ""
                    }
                }
            ]
        },
        "lanjutan": {
            "title": "Keterampilan Lanjutan",
            "description": "Kuasai seni persuasi dan debat.",
            "icon_class": "bi-trophy",
            "materials": [
                {
                    "type": "video",
                    "title": "Materi 1: Seni Persuasi & Retorika",
                    "content": {
                        "url": "videos/lanjutan/dummy.mp4",
                        "description": "Pahami pilar-pilar retorika dari Aristoteles: Ethos, Pathos, dan Logos, untuk membangun argumen yang tak terbantahkan."
                    }
                },
                {
                    "type": "text",
                    "title": "Materi 2: Mengenali Sesat Pikir (Logical Fallacies)",
                    "content": {
                        "body": "Debat seringkali dicemari oleh argumen yang cacat secara logika. Kenali berbagai jenis sesat pikir seperti 'Ad Hominem' dan 'Strawman' agar Anda tidak terjebak.",
                        "iframe_url": ""
                    }
                }
            ]
        }
    }
    return data
