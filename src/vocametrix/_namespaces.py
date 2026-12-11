"""
Ergonomic namespace classes exposed on VocametrixClient.

Each namespace hides upload patterns, case-style differences, and SSE auth
quirks. Parameters and return values are plain Python dicts (snake_case).
Endpoints not covered here are accessible via the generated client in
`vocametrix._generated`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Iterator, Optional, Union
from pathlib import Path

import httpx

from ._http import (
    AudioInput,
    request_with_retry,
    upload_assign_file_id,
    upload_blob_url,
    sse_stream,
)
from ._response_types import (
    AbiResult,
    AvqiResult,
    CppResult,
    DsiResult,
    EgemapsResult,
    FormantStatisticsResult,
    GneResult,
    H1H2Result,
    HnrResult,
    JitterShimmerResult,
    PhonemeResult,
    PronunciationResult,
    ProsodySimilarityResult,
    SoundLevelResult,
    SpectralResult,
    SzRatioResult,
    TtsResult,
    VoiceDynamicsResult,
    DdkResult,
    VrpResult,
)


def transcript_text(transcript: Dict[str, Any]) -> Optional[str]:
    phrases = transcript.get("combinedRecognizedPhrases") or [{}]
    return phrases[0].get("display")


@dataclass
class TranscriptionEvent:
    status: str
    progress: Optional[float]
    display_text: Optional[str]
    raw: Dict[str, Any]

    @property
    def is_terminal_success(self) -> bool:
        # A progress event already says "Succeeded"; the real end is the
        # "complete" event that follows, the only one carrying contentUrl.
        return isinstance(self.raw.get("contentUrl"), str)

    @property
    def is_terminal_failure(self) -> bool:
        return self.status.lower() in ("failed", "error")


class AvqiNamespace:
    def __init__(self, client: httpx.Client, base_url: str, default_email: str = "info@vocametrix.com") -> None:
        self._c = client
        self._base = base_url
        self._default_email = default_email

    def calculate(
        self,
        sustained_vowel: AudioInput,
        connected_speech: AudioInput,
        version: str = "v03.01",
        email: Optional[str] = None,
        sample_rate: Optional[int] = None,
    ) -> AvqiResult:
        """AVQI from a sustained vowel and connected speech; version is "v03.01" or "v02.03"."""
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        cs_id = upload_assign_file_id(self._c, self._base, connected_speech, effective_email)
        params: Dict[str, str] = {"svFileId": sv_id, "csFileId": cs_id, "version": version}
        # 11025: score on 11,025 Hz copies, the sampling rate of the French validation study
        # (Pommée et al. 2020); use it with the French cut-off 2.33.
        if sample_rate is not None:
            params["sampleRate"] = str(sample_rate)
        resp = request_with_retry(self._c, "GET", f"{self._base}/api/calculate-avqi", params=params)
        return resp.json()


class DsiNamespace:
    def __init__(self, client: httpx.Client, base_url: str, default_email: str = "info@vocametrix.com") -> None:
        self._c = client
        self._base = base_url
        self._default_email = default_email

    def calculate(
        self,
        sustained_vowel: AudioInput,
        mpt: float,
        maximum_f0: float,
        minimum_intensity: float,
        age: int,
        gender: int,
        email: Optional[str] = None,
    ) -> DsiResult:
        """
        DSI. mpt: maximum phonation time (s); maximum_f0: highest F0 (Hz);
        minimum_intensity: softest intensity (dB SPL, needs a calibrated measurement);
        gender: 1 male, 2 female, 3 other.
        """
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/calculate-dsi",
            params={
                "svFileId": sv_id, "mpt": mpt, "maximumF0": maximum_f0,
                "minimumIntensity": minimum_intensity, "age": age, "gender": gender,
            },
        )
        return resp.json()


class CppNamespace:
    def __init__(self, client: httpx.Client, base_url: str, default_email: str = "info@vocametrix.com") -> None:
        self._c = client
        self._base = base_url
        self._default_email = default_email

    def calculate(self, sustained_vowel: AudioInput, email: Optional[str] = None) -> CppResult:
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        resp = request_with_retry(self._c, "GET", f"{self._base}/api/calculate-cpp", params={"svFileId": sv_id})
        return resp.json()


class HnrNamespace:
    def __init__(self, client: httpx.Client, base_url: str, default_email: str = "info@vocametrix.com") -> None:
        self._c = client
        self._base = base_url
        self._default_email = default_email

    def calculate(
        self,
        sustained_vowel: AudioInput,
        age: int,
        gender: int = 1,
        email: Optional[str] = None,
    ) -> HnrResult:
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/calculate-hnr-multiband",
            params={"svFileId": sv_id, "age": age, "gender": gender},
        )
        return resp.json()


class JitterShimmerNamespace:
    def __init__(self, client: httpx.Client, base_url: str, default_email: str = "info@vocametrix.com") -> None:
        self._c = client
        self._base = base_url
        self._default_email = default_email

    def calculate(self, sustained_vowel: AudioInput, email: Optional[str] = None) -> JitterShimmerResult:
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        resp = request_with_retry(self._c, "GET", f"{self._base}/api/jitter-shimmer", params={"svFileId": sv_id})
        return resp.json()


class VrpNamespace:
    """
    Vocal range (ambitus) from a glissando, F0 only.

    The backend endpoint is /api/calculate-ambitus. It measures pitch, not
    intensity, so it is not a full Voice Range Profile (phonetogram). The
    namespace keeps the name ``vrp`` for backward compatibility.
    """
    def __init__(self, client: httpx.Client, base_url: str, default_email: str = "info@vocametrix.com") -> None:
        self._c = client
        self._base = base_url
        self._default_email = default_email

    def calculate(
        self,
        sustained_vowel: AudioInput,
        age: int = 30,
        gender: int = 1,
        email: Optional[str] = None,
    ) -> VrpResult:
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/calculate-ambitus",
            params={"svFileId": sv_id, "age": age, "gender": gender},
        )
        return resp.json()


class PronunciationNamespace:
    def __init__(self, client: httpx.Client, base_url: str) -> None:
        self._c = client
        self._base = base_url

    def assess(
        self,
        audio: AudioInput,
        reference_text: str,
        locale: str = "en-US",
    ) -> PronunciationResult:
        blob_url = upload_blob_url(self._c, self._base, audio)
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/pronunciation-assessment",
            json={"blobURL": blob_url, "referenceText": reference_text, "locale": locale},
        )
        return resp.json()


class TranscriptionNamespace:
    def __init__(self, client: httpx.Client, base_url: str, api_key: str) -> None:
        self._c = client
        self._base = base_url
        self._key = api_key

    def stream(self, audio: AudioInput, locale: str = "en-US") -> Iterator[TranscriptionEvent]:
        """Upload audio and stream SSE transcription progress events."""
        blob_url = upload_blob_url(self._c, self._base, audio)
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/offline-speech-to-text",
            json={"blobURL": blob_url, "locale": locale},
        )
        transcription_id: str = resp.json()["transcriptionId"]

        for payload in sse_stream(self._base, transcription_id, self._key):
            event = TranscriptionEvent(
                status=payload.get("status", ""),
                progress=payload.get("progress"),
                display_text=payload.get("displayText"),
                raw=payload,
            )
            if event.is_terminal_success:
                # The terminal event links to the Azure transcript JSON; the text is there.
                transcript = httpx.get(payload["contentUrl"], timeout=60.0).json()
                event.status = "Succeeded"
                event.display_text = transcript_text(transcript)
            yield event


class TtsNamespace:
    def __init__(self, client: httpx.Client, base_url: str) -> None:
        self._c = client
        self._base = base_url

    def synthesize(
        self,
        text: str,
        locale: str = "en-US",
        voice_name: Optional[str] = None,
    ) -> TtsResult:
        body: Dict[str, Any] = {"text": text, "language": locale}
        if voice_name:
            body["voice"] = voice_name
        resp = request_with_retry(self._c, "POST", f"{self._base}/api/text-to-speech", json=body)
        return resp.json()


class PhonemeNamespace:
    def __init__(self, client: httpx.Client, base_url: str, default_email: str = "info@vocametrix.com") -> None:
        self._c = client
        self._base = base_url
        self._default_email = default_email

    def detect(
        self,
        audio: AudioInput,
        language: str = "fr-FR",
        email: Optional[str] = None,
        model: Optional[str] = None,
    ) -> PhonemeResult:
        """Phoneme detection; language is "fr-FR" or "et-EE".

        model (French only): "logatome-adultes-champion" is recommended for logatomes
        and isolated syllables; leave it None for the baseline model (continuous speech).
        """
        effective_email = email if email is not None else self._default_email
        file_id = upload_assign_file_id(self._c, self._base, audio, effective_email)
        body = {"fileId": file_id, "language": language}
        if model is not None:
            body["model"] = model
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/analyze-phonemes-live",
            json=body,
        )
        return resp.json()


class StutteringNamespace:
    def __init__(self, client: httpx.Client, base_url: str, default_email: str = "info@vocametrix.com") -> None:
        self._c = client
        self._base = base_url
        self._default_email = default_email

    def classify(
        self,
        audio: AudioInput,
        email: Optional[str] = None,
        poll_interval: float = 5.0,
        timeout: float = 620.0,
    ) -> Dict[str, Any]:
        """
        Classify stuttering events in the audio file.

        Polls /api/therapy-status/{session_id} and fetches results from
        /api/therapy-result/{session_id}. The server reuses its therapy-planning
        job system for stuttering classification — these therapy endpoints are
        intentional, not a routing mistake.

        Raises VocametrixServerError if the job fails or does not complete within
        `timeout` seconds.
        """
        import time as _time
        from .exceptions import VocametrixServerError

        effective_email = email if email is not None else self._default_email
        file_id = upload_assign_file_id(self._c, self._base, audio, effective_email)
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/classify-stuttering",
            json={"fileId": file_id},
        )
        session_id: str = resp.json()["session_id"]

        elapsed = 0.0
        while elapsed < timeout:
            _time.sleep(poll_interval)
            elapsed += poll_interval
            status_r = request_with_retry(
                self._c, "GET", f"{self._base}/api/therapy-status/{session_id}",
            )
            payload = status_r.json()
            state = payload.get("status", payload.get("state", ""))
            if state in ("completed", "succeeded", "done"):
                break
            if state in ("failed", "error"):
                raise VocametrixServerError(f"Stuttering classification failed: {payload}")
        else:
            raise VocametrixServerError(
                f"Stuttering classification timed out after {timeout}s (session={session_id})"
            )

        result_r = request_with_retry(
            self._c, "GET", f"{self._base}/api/therapy-result/{session_id}",
        )
        return result_r.json()


class ProsodyNamespace:
    def __init__(self, client: httpx.Client, base_url: str, default_email: str = "info@vocametrix.com") -> None:
        self._c = client
        self._base = base_url
        self._default_email = default_email

    def similarity(
        self,
        model: AudioInput,
        learner: AudioInput,
        email: Optional[str] = None,
    ) -> ProsodySimilarityResult:
        effective_email = email if email is not None else self._default_email
        model_id = upload_assign_file_id(self._c, self._base, model, effective_email)
        user_id = upload_assign_file_id(self._c, self._base, learner, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/calculate-prosody-similarity",
            params={"modelFileId": model_id, "userFileId": user_id},
        )
        return resp.json()


class EgemapsNamespace:
    def __init__(self, client: httpx.Client, base_url: str, default_email: str = "info@vocametrix.com") -> None:
        self._c = client
        self._base = base_url
        self._default_email = default_email

    def extract(self, audio: AudioInput, email: Optional[str] = None) -> EgemapsResult:
        effective_email = email if email is not None else self._default_email
        file_id = upload_assign_file_id(self._c, self._base, audio, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/gemaps-extract",
            params={"fileId": file_id},
        )
        return resp.json()


class SoundLevelNamespace:
    def __init__(self, client: httpx.Client, base_url: str) -> None:
        self._c = client
        self._base = base_url

    def measure(
        self,
        audio: AudioInput,
        start_sec: float = 0.001,
        end_sec: Optional[float] = None,
    ) -> SoundLevelResult:
        if start_sec == 0.0:
            from .exceptions import VocametrixValidationError
            raise VocametrixValidationError(
                "start_sec=0 is rejected by the backend (treated as falsy). "
                "Pass start_sec=0.001 as the minimum offset."
            )

        blob_url = upload_blob_url(self._c, self._base, audio)
        # stop_sec is required; a value past the end of the file means "to the end".
        body: Dict[str, Any] = {
            "blobUrl": blob_url, "start_sec": start_sec,
            "stop_sec": end_sec if end_sec is not None else 999999,
        }
        resp = request_with_retry(self._c, "POST", f"{self._base}/api/soundLevel", json=body)
        return resp.json()


class AdvancedVoiceAnalysisNamespace:
    """
    Advanced voice analysis endpoints — all require a sustained vowel recording.
    All use the assignFileId upload pattern.
    """

    def __init__(self, client: httpx.Client, base_url: str, default_email: str = "info@vocametrix.com") -> None:
        self._c = client
        self._base = base_url
        self._default_email = default_email

    def calculate_h1h2(
        self,
        sustained_vowel: AudioInput,
        gender: int = 1,
        email: Optional[str] = None,
    ) -> H1H2Result:
        """H1*-H2*: formant-corrected harmonic difference, a measure of vocal fold adduction."""
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/calculate-h1-h2",
            params={"svFileId": sv_id, "gender": gender},
        )
        return resp.json()

    def calculate_spectral(
        self,
        sustained_vowel: AudioInput,
        age: int,
        gender: int = 1,
        email: Optional[str] = None,
    ) -> SpectralResult:
        """Advanced spectral measures (spectral moments, alpha ratio, LTAS slope and tilt)."""
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/calculate-spectral-advanced",
            params={"svFileId": sv_id, "age": age, "gender": gender},
        )
        return resp.json()

    def calculate_sz_ratio(
        self,
        sustained_s: AudioInput,
        sustained_z: AudioInput,
        patient_age: int,
        gender: int = 1,
        email: Optional[str] = None,
    ) -> SzRatioResult:
        """S/Z ratio: longest sustained /s/ divided by longest sustained /z/."""
        effective_email = email if email is not None else self._default_email
        s_id = upload_assign_file_id(self._c, self._base, sustained_s, effective_email)
        z_id = upload_assign_file_id(self._c, self._base, sustained_z, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/calculate-sz-ratio",
            params={"sFileId": s_id, "zFileId": z_id, "patientAge": patient_age, "gender": gender},
        )
        return resp.json()

    def calculate_gne(
        self,
        sustained_vowel: AudioInput,
        email: Optional[str] = None,
    ) -> GneResult:
        """GNE: Glottal-to-Noise Excitation ratio."""
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/calculate-gne",
            params={"svFileId": sv_id},
        )
        return resp.json()

    def calculate_formant_statistics(
        self,
        sustained_vowel: AudioInput,
        age: int,
        gender: int = 1,
        email: Optional[str] = None,
    ) -> FormantStatisticsResult:
        """Formant statistics (F1 to F4 means and ranges)."""
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/calculate-formant-statistics",
            params={"svFileId": sv_id, "age": age, "gender": gender},
        )
        return resp.json()

    def calculate_abi(
        self,
        sustained_vowel: AudioInput,
        connected_speech: AudioInput,
        email: Optional[str] = None,
    ) -> AbiResult:
        """ABI: Acoustic Breathiness Index, from a sustained vowel and connected speech."""
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        cs_id = upload_assign_file_id(self._c, self._base, connected_speech, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/calculate-abi",
            params={"svFileId": sv_id, "csFileId": cs_id},
        )
        return resp.json()

    def calculate_voice_dynamics(
        self,
        sustained_vowel: AudioInput,
        age: int,
        gender: int = 1,
        email: Optional[str] = None,
    ) -> VoiceDynamicsResult:
        """Voice dynamics: intensity statistics and pitch-intensity correlation (relative dB)."""
        effective_email = email if email is not None else self._default_email
        sv_id = upload_assign_file_id(self._c, self._base, sustained_vowel, effective_email)
        resp = request_with_retry(
            self._c, "GET", f"{self._base}/api/calculate-voice-dynamics",
            params={"svFileId": sv_id, "age": age, "gender": gender},
        )
        return resp.json()

    def measure_ddk(
        self,
        audio: AudioInput,
        task: str,
        gender: Optional[str] = None,
        age: Optional[int] = None,
        email: Optional[str] = None,
    ) -> DdkResult:
        """Oral diadochokinesis: syllable rate, regularity (COV, nPVI) and acceleration.

        ``task`` is "pa", "ta", "ka", "pataka" (as fast as possible) or
        "pa_steady" (/pa/ at a regular pace). With ``gender`` ("male" or
        "female") and an ``age`` of 65 to 86, the result includes the Pierce
        et al. 2013 norm for the rate over the first 9 syllables.
        """
        effective_email = email if email is not None else self._default_email
        file_id = upload_assign_file_id(self._c, self._base, audio, effective_email)
        params: Dict[str, Any] = {"fileId": file_id, "task": task}
        if gender is not None:
            params["gender"] = gender
        if age is not None:
            params["age"] = age
        resp = request_with_retry(self._c, "GET", f"{self._base}/api/measure-ddk", params=params)
        return resp.json()


class AiAgentsNamespace:
    """
    AI agent endpoints — single-shot Azure AI Foundry agents.
    All accept JSON bodies and return JSON. No audio upload required.
    """

    def __init__(self, client: httpx.Client, base_url: str) -> None:
        self._c = client
        self._base = base_url

    def therapy_plan(
        self,
        session_metadata: Dict[str, Any],
        wav2vec_output: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Generate a therapy recommendation from session metadata and wav2vec output."""
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/therapy-planning-agent",
            json={"sessionMetadata": session_metadata, "wav2vecOutput": wav2vec_output},
        )
        return resp.json()

    def speech_exercise(
        self,
        patient_profile: Dict[str, Any],
        difficulty: str = "medium",
    ) -> Dict[str, Any]:
        """Generate personalised speech exercises."""
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/speech-exercise-generator",
            json={"patientProfile": patient_profile, "difficulty": difficulty},
        )
        return resp.json()

    def syntax_check(self, text: str, language: str = "en") -> Dict[str, Any]:
        """AI syntax checker for clinical notes."""
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/syntax-checker-agent",
            json={"text": text, "language": language},
        )
        return resp.json()

    def spell_check(self, text: str, language: str = "en") -> Dict[str, Any]:
        """AI spell checker for clinical notes."""
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/spell-agent",
            json={"text": text, "language": language},
        )
        return resp.json()

    def interpret_metrics(
        self,
        metrics: Dict[str, Any],
        praat_results: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Interpret voice metrics in plain language for clinicians."""
        body: Dict[str, Any] = {"metrics": metrics}
        if praat_results is not None:
            body["praatResults"] = praat_results
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/voice-metrics-interpreter",
            json=body,
        )
        return resp.json()

    def adaptive_exercise(
        self,
        patient_id: str,
        session_history: list,
    ) -> Dict[str, Any]:
        """Generate adaptive exercises based on session history."""
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/adaptive-exercise-agent",
            json={"patientId": patient_id, "sessionHistory": session_history},
        )
        return resp.json()

    def french_to_ipa(self, phonetic_input: list) -> Dict[str, Any]:
        """Convert French phonetic input to IPA."""
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/french-to-ipa-agent",
            json={"phoneticInput": phonetic_input},
        )
        return resp.json()

    def word_list(
        self,
        target_phoneme: str,
        difficulty: str = "medium",
        locale: str = "en-US",
    ) -> Dict[str, Any]:
        """Generate a word list targeting a specific phoneme."""
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/word-list-generator",
            json={"targetPhoneme": target_phoneme, "difficulty": difficulty, "locale": locale},
        )
        return resp.json()

    def therapist_assistant(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Speech therapist AI assistant for clinical queries."""
        body: Dict[str, Any] = {"query": query}
        if context is not None:
            body["context"] = context
        resp = request_with_retry(
            self._c, "POST", f"{self._base}/api/speech-therapist-assistant",
            json=body,
        )
        return resp.json()
