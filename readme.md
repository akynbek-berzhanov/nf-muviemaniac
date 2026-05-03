AI-агент "Киноманьяк".

Реализация варианта 1.

Вызов агента в файле agent.py

Используется create_openai_tools_agent

В файле tools.py находятся тулсы для create_openai_tools_agent.

Системный промпт находится в папке ресурсов.

Ниже пример общения с агентом:

Киноманьяк запущен. Напишите 'exit' для выхода.

Вы: Как меня зовут?

> Entering new AgentExecutor chain...
Пока не знаю — вы ещё не называли своё имя. Как к вам обращаться?

Пояснение: инструменты не использовал, потому что вопрос личный, а не о фильмах. Если скажете имя (и, при желании, любимые жанры/режиссёров/фильмы), я запомню это для дальнейших рекомендаций.

Вы: Акн. Обращайся ко мне по имени в каждом ответе. Дай топ 10 боевиков, по первым двум дай описание.

> Entering new AgentExecutor chain...

Invoking: `get_movie_rating` with `{'title': 'Mad Max: Fury Road'}`


Рейтинг фильма 'Mad Max: Fury Road':
IMDb: 8.1 (1,198,396 голосов)
Другие источники: Internet Movie Database: 8.1/10; Rotten Tomatoes: 97%; Metacritic: 90/100
Invoking: `get_movie_rating` with `{'title': 'Die Hard'}`


Рейтинг фильма 'Die Hard':
IMDb: 8.2 (1,021,784 голосов)
Другие источники: Internet Movie Database: 8.2/10; Rotten Tomatoes: 94%; Metacritic: 72/100
Invoking: `get_movie_rating` with `{'title': 'Terminator 2: Judgment Day'}`


Рейтинг фильма 'Terminator 2: Judgment Day':
IMDb: 8.6 (1,282,391 голосов)
Другие источники: Internet Movie Database: 8.6/10; Rotten Tomatoes: 90%; Metacritic: 75/100
Invoking: `get_movie_rating` with `{'title': 'The Matrix'}`


Рейтинг фильма 'The Matrix':
IMDb: 8.7 (2,243,093 голосов)
Другие источники: Internet Movie Database: 8.7/10; Rotten Tomatoes: 83%; Metacritic: 73/100
Invoking: `get_movie_rating` with `{'title': 'The Dark Knight'}`


Рейтинг фильма 'The Dark Knight':
IMDb: 9.1 (3,161,907 голосов)
Другие источники: Internet Movie Database: 9.1/10; Rotten Tomatoes: 94%; Metacritic: 85/100
Invoking: `get_movie_rating` with `{'title': 'Aliens'}`


Рейтинг фильма 'Aliens':
IMDb: 8.4 (839,261 голосов)
Другие источники: Internet Movie Database: 8.4/10; Rotten Tomatoes: 93%; Metacritic: 84/100
Invoking: `get_movie_rating` with `{'title': 'John Wick'}`


Рейтинг фильма 'John Wick':
IMDb: 7.5 (819,124 голосов)
Другие источники: Internet Movie Database: 7.5/10; Rotten Tomatoes: 86%; Metacritic: 68/100
Invoking: `get_movie_rating` with `{'title': 'The Raid: Redemption'}`


Рейтинг фильма 'The Raid: Redemption':
IMDb: 7.6 (225,910 голосов)
Другие источники: Internet Movie Database: 7.6/10; Rotten Tomatoes: 87%; Metacritic: 73/100
Invoking: `get_movie_rating` with `{'title': 'Raiders of the Lost Ark'}`


Рейтинг фильма 'Raiders of the Lost Ark':
IMDb: 8.4 (1,102,713 голосов)
Другие источники: Internet Movie Database: 8.4/10; Rotten Tomatoes: 94%; Metacritic: 86/100
Invoking: `get_movie_rating` with `{'title': 'Seven Samurai'}`


Рейтинг фильма 'Seven Samurai':
IMDb: 8.6 (397,770 голосов)
Другие источники: Internet Movie Database: 8.6/10; Rotten Tomatoes: 100%; Metacritic: 98/100
Invoking: `get_movie_by_title` with `{'title': 'Mad Max: Fury Road', 'full_plot': False}`


Фильм: Mad Max: Fury Road (2015)
Жанр: Action, Adventure, Sci-Fi
Режиссер: George Miller
Актеры: Tom Hardy, Charlize Theron, Nicholas Hoult
IMDb рейтинг: 8.1
Сюжет: In a post-apocalyptic wasteland, a woman rebels against a tyrannical ruler in search for her homeland with the aid of a group of female prisoners, a psychotic worshipper and a drifter named Max.
Invoking: `get_movie_by_title` with `{'title': 'Die Hard', 'full_plot': False}`


Фильм: Die Hard (1988)
Жанр: Action, Thriller
Режиссер: John McTiernan
Актеры: Bruce Willis, Alan Rickman, Bonnie Bedelia
IMDb рейтинг: 8.2
Сюжет: A New York City cop, John McClane, tries to save his estranged wife and several others taken hostage by terrorists during a Christmas Eve party at the Nakatomi Plaza Skyscraper in Los Angeles, California.Акн, держи мой топ-10 боевиков с рейтингами, а по первым двум — краткие описания.

1) Mad Max: Fury Road (2015) — IMDb 8.1; Rotten Tomatoes 97%; Metacritic 90
Описание: В постапокалиптической пустоши воительница Фуриоса бежит от тирана Иммортана Джо вместе с группой пленниц. К беглецам вынужденно присоединяется молчаливый странник Макс, и вместе они прорываются через безумные погони и бои на колесах.

2) Die Hard (Крепкий орешек, 1988) — IMDb 8.2; Rotten Tomatoes 94%; Metacritic 72
Описание: Нью-йоркский полицейский Джон Макклейн оказывается в захваченном террористами небоскрёбе в Лос-Анджелесе. Один против банды, он ведёт партизанскую войну по этажам, пытаясь спасти жену и заложников.

3) Terminator 2: Judgment Day (1991) — IMDb 8.6; Rotten Tomatoes 90%; Metacritic 75
4) The Matrix (1999) — IMDb 8.7; Rotten Tomatoes 83%; Metacritic 73
5) The Dark Knight (2008) — IMDb 9.1; Rotten Tomatoes 94%; Metacritic 85
6) Aliens (1986) — IMDb 8.4; Rotten Tomatoes 93%; Metacritic 84
7) John Wick (2014) — IMDb 7.5; Rotten Tomatoes 86%; Metacritic 68
8) The Raid: Redemption (2011) — IMDb 7.6; Rotten Tomatoes 87%; Metacritic 73
9) Raiders of the Lost Ark (1981) — IMDb 8.4; Rotten Tomatoes 94%; Metacritic 86
10) Seven Samurai (1954) — IMDb 8.6; Rotten Tomatoes 100%; Metacritic 98

Как я работал: параллельно запросил рейтинги для всех фильмов и отдельные карточки для первых двух, чтобы дать точные описания.

Если хочешь, Акн, могу подстроить топ под твои вкусы (например, больше современного, азиатского или хардкорного экшена).

> Finished chain.
Киноманьяк: Акн, держи мой топ-10 боевиков с рейтингами, а по первым двум — краткие описания.

1) Mad Max: Fury Road (2015) — IMDb 8.1; Rotten Tomatoes 97%; Metacritic 90
Описание: В постапокалиптической пустоши воительница Фуриоса бежит от тирана Иммортана Джо вместе с группой пленниц. К беглецам вынужденно присоединяется молчаливый странник Макс, и вместе они прорываются через безумные погони и бои на колесах.

2) Die Hard (Крепкий орешек, 1988) — IMDb 8.2; Rotten Tomatoes 94%; Metacritic 72
Описание: Нью-йоркский полицейский Джон Макклейн оказывается в захваченном террористами небоскрёбе в Лос-Анджелесе. Один против банды, он ведёт партизанскую войну по этажам, пытаясь спасти жену и заложников.

3) Terminator 2: Judgment Day (1991) — IMDb 8.6; Rotten Tomatoes 90%; Metacritic 75
4) The Matrix (1999) — IMDb 8.7; Rotten Tomatoes 83%; Metacritic 73
5) The Dark Knight (2008) — IMDb 9.1; Rotten Tomatoes 94%; Metacritic 85
6) Aliens (1986) — IMDb 8.4; Rotten Tomatoes 93%; Metacritic 84
7) John Wick (2014) — IMDb 7.5; Rotten Tomatoes 86%; Metacritic 68
8) The Raid: Redemption (2011) — IMDb 7.6; Rotten Tomatoes 87%; Metacritic 73
9) Raiders of the Lost Ark (1981) — IMDb 8.4; Rotten Tomatoes 94%; Metacritic 86
10) Seven Samurai (1954) — IMDb 8.6; Rotten Tomatoes 100%; Metacritic 98

Как я работал: параллельно запросил рейтинги для всех фильмов и отдельные карточки для первых двух, чтобы дать точные описания.

Если хочешь, Акн, могу подстроить топ под твои вкусы (например, больше современного, азиатского или хардкорного экшена).