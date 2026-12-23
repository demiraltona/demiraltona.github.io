addEventListener("DOMContentLoaded", function () {
  new PagefindUI({ element: "#ara", showSubResults: false, showImages: false, resetStyles: false, pageSize: 12,
    translations: { placeholder: "Yazılarda ara", clear_search: "Temizle", load_more: "Daha fazla göster", search_label: "Yazılarda ara",
      zero_results: "“[SEARCH_TERM]” için sonuç bulunamadı", many_results: "“[SEARCH_TERM]” için [COUNT] yazı",
      one_result: "“[SEARCH_TERM]” için [COUNT] yazı", searching: "“[SEARCH_TERM]” aranıyor…" } });
});
