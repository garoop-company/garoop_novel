import type { BlogPost } from './types';
import { POSTS } from './posts';
import { blogImages } from './images';

export { blogImages } from './images';

export type { BlogPost } from './types';

/** 新しい順（同じ日は slug 順） */
export const posts: BlogPost[] = [...POSTS].sort(
    (a, b) => b.publishedAt.localeCompare(a.publishedAt) || a.slug.localeCompare(b.slug),
);

export function getPost(slug: string): BlogPost | undefined {
    return posts.find((p) => p.slug === slug);
}

/** "2026-10-30" → "2026年10月30日" */
export function formatBlogDate(date: string): string {
    const [y, m, d] = date.split('-').map(Number);
    return `${y}年${m}月${d}日`;
}

/** 本文の真ん中あたりの ## 見出しの前に、images.ts の本文の画像を差し込んだ Markdown を返す */
export function bodyWithImage(post: BlogPost): string {
    const inline = blogImages[post.slug]?.inline;
    if (!inline) return post.body;
    const heads = [...post.body.matchAll(/^## /gm)];
    const at = heads[inline.at]?.index;
    if (at === undefined) return post.body;
    const credit = inline.credit ? ` "${inline.credit}"` : '';
    return `${post.body.slice(0, at)}![${inline.alt}](${inline.src}${credit})\n\n${post.body.slice(at)}`;
}
