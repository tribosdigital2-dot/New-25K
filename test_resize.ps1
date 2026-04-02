Add-Type -AssemblyName System.Drawing

$sourcePath = "C:\Users\Pedro Santos\Desktop\Produtos\SUPER NICHE\images\1-1.png"
$destPath = "C:\Users\Pedro Santos\Desktop\Produtos\SUPER NICHE\images\1-1-resized.png"

if (Test-Path $sourcePath) {
    try {
        $img = [System.Drawing.Image]::FromFile($sourcePath)
        $width = 400
        $height = [int]($img.Height * ($width / $img.Width))
        
        $bitmap = new-object System.Drawing.Bitmap $width, $height
        $graph = [System.Drawing.Graphics]::FromImage($bitmap)
        $graph.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
        
        $graph.DrawImage($img, 0, 0, $width, $height)
        $bitmap.Save($destPath, [System.Drawing.Imaging.ImageFormat]::Png)
        
        $img.Dispose()
        $bitmap.Dispose()
        $graph.Dispose()
        
        Write-Host "Success: Resized to $destPath"
    } catch {
        Write-Host "Error: $_"
    }
} else {
    Write-Host "File not found: $sourcePath"
}
