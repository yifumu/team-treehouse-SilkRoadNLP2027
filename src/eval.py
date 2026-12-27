
from torchmetrics.text import CharErrorRate, CHRFScore
from collections.abc import Sequence
import unicodedata

ZWNJ = "\u200c"

class Scorer:
    def __init__(self, iso_code: str) -> None:
        self.normalized_cer = CharErrorRate()
        self.chrf = CHRFScore()
        self.iso_code = iso_code
        # what does exact match mean?
    
    def _normalize(self, seq: Sequence) -> Sequence:
        """
        Special normalization logic as specified in the Evaluation tab of
        https://www.codabench.org/competitions/18385/#/pages-tab
        """

        seq = [ unicodedata.normalize("NFC", s) for s in seq ]
        seq = [ s.strip() for s in seq ]

        if self.iso_code == "tgk":
            seq = [ s.replace("-", "") for s in seq ]
        elif self.iso_code == "fa":
            seq = [ s.replace(ZWNJ, "") for s in seq ]
            
        return seq

    def score(self, preds: Sequence, refs: Sequence) -> None:
        #### TESTING IF NORMALIZATION WORKED BEFORE  ####
        # print("Is NFC before?", unicodedata.is_normalized("NFC", preds[1])) # False
        # if self.iso_code == "tgk":
        #     print("before norm contains dash?: ", "-" in preds[1])

        # if self.iso_code == "fa":
        #     print("before norm contains ZWNJ?: ", ZWNJ in refs[0])
        # normalize both reference and hypothesis


        preds = self._normalize(preds)
        refs = self._normalize(refs)

        #### TESTING IF NORMALIZATION WORKED AFTER  ####
        # print("Is NFC after? ", unicodedata.is_normalized("NFC", preds[1]))   # True
        # if self.iso_code == "tgk":
        #     print("after norm contains dash?: ", "-" in preds[1])

        # if self.iso_code == "fa":
        #     print("after norm contains ZWNJ?: ", ZWNJ in refs[0])

        
        print(f"Normalized CER: {self.normalized_cer(preds, refs)}")
        print(f"ChrF: {self.chrf(preds, refs)}")
