$ErrorActionPreference = 'Continue'
$ProjectRoot = $PSScriptRoot
$LogPath = Join-Path $ProjectRoot '.auto-push.log'
$IgnoredDirectories = '(^|\\)(\.git|\.venv|venv|__pycache__)(\\|$)'

function Write-Log([string]$Message) {
    $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $Message`r`n"
    [System.IO.File]::AppendAllText($LogPath, $line, [System.Text.Encoding]::UTF8)
}

function Get-ProjectSnapshot {
    $entries = Get-ChildItem -LiteralPath $ProjectRoot -Recurse -File -Force -ErrorAction Stop |
        Where-Object {
            $relative = $_.FullName.Substring($ProjectRoot.Length).TrimStart('\')
            $relative -ne '.auto-push.log' -and $relative -notmatch $IgnoredDirectories
        } |
        Sort-Object FullName |
        ForEach-Object {
            $relative = $_.FullName.Substring($ProjectRoot.Length).TrimStart('\')
            $hash = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256 -ErrorAction Stop).Hash
            "$relative`t$hash"
        }
    return ($entries -join "`n")
}

function Save-And-Push {
    $output = & git -C $ProjectRoot add -A 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Log "git add failed: $($output -join ' ')"
        return
    }

    & git -C $ProjectRoot diff --cached --quiet
    if ($LASTEXITCODE -eq 0) { return }
    if ($LASTEXITCODE -ne 1) {
        Write-Log 'git diff --cached failed.'
        return
    }

    $message = 'Auto-save: ' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
    $output = & git -C $ProjectRoot commit -m $message 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Log "git commit failed: $($output -join ' ')"
        return
    }
    Write-Log "Committed: $message"

    $output = & git -C $ProjectRoot push origin main 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Log "git push failed: $($output -join ' ')"
        return
    }
    Write-Log "Pushed: $($output -join ' ')"
}

try {
    $lastSnapshot = Get-ProjectSnapshot
    Write-Log 'Watcher started.'
    while ($true) {
        Start-Sleep -Seconds 2
        $snapshot = Get-ProjectSnapshot
        if ($snapshot -ne $lastSnapshot) {
            Start-Sleep -Seconds 2
            $stableSnapshot = Get-ProjectSnapshot
            if ($stableSnapshot -ne $snapshot) {
                $lastSnapshot = $stableSnapshot
                continue
            }
            $lastSnapshot = $stableSnapshot
            Save-And-Push
        }
    }
}
catch {
    Write-Log "Watcher stopped: $($_.Exception.Message)"
    throw
}