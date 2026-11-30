import type { Metadata } from "next";
import { CatalogSection } from "@/components/catalog-section";
import { SiteFooter } from "@/components/site-footer";
import { SiteHeader } from "@/components/site-header";
import { copy, getLanguage } from "@/lib/i18n";

export const metadata: Metadata = {
  title: "Produtos já importados | ATC China Brasil",
  description:
    "Produtos já importados pela ATC China Brasil, apresentados como referência das operações realizadas e da nossa capacidade de atendimento.",
};

type CatalogPageProps = {
  searchParams?: Promise<{
    lang?: string;
  }>;
};

export default async function CatalogPage({ searchParams }: CatalogPageProps) {
  const params = await searchParams;
  const lang = getLanguage(params?.lang);
  const content = copy[lang];

  return (
    <>
      <SiteHeader lang={lang} content={content.header} />
      <main>
        <CatalogSection lang={lang} />
      </main>
      <SiteFooter content={content.footer} />
    </>
  );
}
