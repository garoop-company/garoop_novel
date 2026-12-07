// このファイルは operation/.claude/scripts/site_blog_images.py が書き出す（手で直さない）。
// eyecatch: 書き手の写真＋タイトルの見出し画像（一覧・記事の先頭・OGP）
// inline: 本文に入れる画像。at = sections の記事は「at 番目（0始まり）のセクションのあと」、
//         本文が Markdown の記事は「at 番目（0始まり）の ## 見出しの前」。credit はフリー素材の出典
export type BlogImages = {
  eyecatch: string;
  inline?: { src: string; alt: string; at: number; credit?: string };
};

export const blogImages: Record<string, BlogImages> = {
  "reader-becomes-the-hero-byus": {
    eyecatch: "/images/blog/eyecatch/reader-becomes-the-hero-byus.webp",
    inline: { src: "https://data.garoop.jp/garoop-asset/resized/1200x630/garoop-novel-1200x630.png", alt: "Garoop Novel（親子でひらく、AIとつくる物語）", at: 3 },
  },
  "say-how-ai-helped": {
    eyecatch: "/images/blog/eyecatch/say-how-ai-helped.webp",
    inline: { src: "https://data.garoop.jp/garoop-asset/resized/1200x630/garoop-novel-1200x630.png", alt: "Garoop Novel（親子でひらく、AIとつくる物語）", at: 3 },
  },
  "story-to-screen-tools": {
    eyecatch: "/images/blog/eyecatch/story-to-screen-tools.webp",
    inline: { src: "/images/blog/stock/laptop-2.webp", alt: "分析画面を開いたノートパソコン", at: 3, credit: "https://unsplash.com/photos/zKyy5qarc7g" },
  },
  "characters-with-taste": {
    eyecatch: "/images/blog/eyecatch/characters-with-taste.webp",
    inline: { src: "/images/blog/stock/laptop-2.webp", alt: "分析画面を開いたノートパソコン", at: 3, credit: "https://unsplash.com/photos/zKyy5qarc7g" },
  },
  "ai-film-human-story": {
    eyecatch: "/images/blog/eyecatch/ai-film-human-story.webp",
    inline: { src: "/images/blog/stock/phone-2.webp", alt: "スマートフォンを手に持つ", at: 3, credit: "https://unsplash.com/photos/sKGpCOu_voE" },
  },
  "tv-drama-ai-sandbox": {
    eyecatch: "/images/blog/eyecatch/tv-drama-ai-sandbox.webp",
    inline: { src: "https://data.garoop.jp/garoop-asset/resized/1200x630/garoop-novel-1200x630.png", alt: "Garoop Novel（親子でひらく、AIとつくる物語）", at: 3 },
  },
  "same-character-every-scene": {
    eyecatch: "/images/blog/eyecatch/same-character-every-scene.webp",
    inline: { src: "https://data.garoop.jp/garoop-asset/resized/1200x630/garoop-novel-1200x630.png", alt: "Garoop Novel（親子でひらく、AIとつくる物語）", at: 3 },
  },
  "story-world-own-ai": {
    eyecatch: "/images/blog/eyecatch/story-world-own-ai.webp",
    inline: { src: "/images/garuchan_detective.png", alt: "探偵のかっこうをしたガルちゃん", at: 4 },
  },
  "ai-manga-fes-readers-vote": {
    eyecatch: "/images/blog/eyecatch/ai-manga-fes-readers-vote.webp",
    inline: { src: "/images/blog/stock/laptop-2.webp", alt: "分析画面を開いたノートパソコン", at: 4, credit: "https://unsplash.com/photos/zKyy5qarc7g" },
  },
  "perfect-is-not-alive": {
    eyecatch: "/images/blog/eyecatch/perfect-is-not-alive.webp",
    inline: { src: "/images/garuchan_detective.png", alt: "探偵のかっこうをしたガルちゃん", at: 4 },
  },
  "legend-makes-the-character": {
    eyecatch: "/images/blog/eyecatch/legend-makes-the-character.webp",
    inline: { src: "/images/blog/stock/sunrise-2.webp", alt: "朝日が差し込む道", at: 4, credit: "https://unsplash.com/photos/qbfNL1bo0Tk" },
  },
};
