/* LDER prototype: deterministic local navigation assistance. No AI, data collection or remote calls. */
(()=>{
  'use strict';
  const replies={
    national:'Start with three public records below. Each has a link to its source. They are examples, not a complete timeline. Native history is part of the story from before the United States began.',
    sources:'A document can prove what its author or institution recorded. It cannot, alone, prove every interpretation. This room links to the original source, names its limits, and keeps disagreements visible.',
    family:'The Family Room leads to the existing Anderson Story reader and local memory drafts. The 1992 manuscript remains unchanged. No shared accounts or family publishing are active in this preview.',
    privacy:'Reading here requires no account. These source links open official sites only when you select them. Family login, private research and public submissions are planned, not enabled.',
    contribute:'Yes. Family memories can be saved without proof of every detail. Choose the family edition and Add a memory. Your photo and words remain a private local draft; sharing or historical verification is a separate review.'
  };
  const output=document.getElementById('lder-reply');
  for(const button of document.querySelectorAll('[data-lder]')){
    button.addEventListener('click',()=>{
      const answer=replies[button.dataset.lder];
      if(answer && output)output.textContent=answer;
    });
  }
})();