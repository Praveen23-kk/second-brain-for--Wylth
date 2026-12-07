# Makes a SCRATCH voiceover with the offline Windows voice, one WAV per line.
# It is a timing guide only. Replace it with a real recording before sending the reel.
#
# "Wylth" is written as "Wealth" below so the computer voice says it that way.
# That pronunciation is an assumption and has not been confirmed.

param(
    [string]$Voice = "Microsoft David Desktop",
    [string]$OutDir = "$PSScriptRoot\audio"
)

Add-Type -AssemblyName System.Speech
New-Item -ItemType Directory -Force $OutDir | Out-Null

# id, speaking rate (-10..10), text
$lines = @(
    @("01", -3, "This is how you find out you've lost a client."),
    @("02", 4, "A redemption request. No warning."),
    @("03", -3, "But the signs were there for weeks."),
    @("04", 3, "Missed sips. A big withdrawal. Nobody joined the dots."),
    @("05", -3, "Wealth joins them for you."),
    @("06", 0, "Its churn predictor rates client risk, zero to a hundred."),
    @("07", 2, "Updated weekly, with the reason. So you call first."),
    @("08", 3, "Then place several clients' orders from one cart. Paperless."),
    @("09", -1, "Your clients see your brand, on your app."),
    @("10", -1, "Wealth promises never to run its own mutual fund distribution business."),
    @("12", 0, "The clients are yours."),
    @("13", 1, "Next time, see it coming. Ask Wealth for a demo.")
)

$fmt = New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(44100, [System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen, [System.Speech.AudioFormat.AudioChannel]::Mono)
$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$synth.SelectVoice($Voice)

foreach ($l in $lines) {
    $path = Join-Path $OutDir ("vo_" + $l[0] + ".wav")
    $synth.Rate = $l[1]
    $synth.SetOutputToWaveFile($path, $fmt)
    $synth.Speak($l[2])
    $synth.SetOutputToNull()
    Write-Output ("wrote " + $path)
}
$synth.Dispose()
