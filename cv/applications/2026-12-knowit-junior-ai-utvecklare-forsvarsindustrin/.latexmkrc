# Lets an editor (or plain `latexmk -pdf cv.tex`) build from inside this folder.
# cv.cls and the \input paths are relative to the cv/ root, two levels up.
ensure_path('TEXINPUTS', '../..');
# Keep the PDF that gets sent in step with what the editor shows. The target
# depends on which file was built, so the cover letter never lands on the CV.
use File::Copy ();
my %sent = ('cv' => 'CV_Douglas_Fernstedt.pdf', 'cover-letter' => 'Personligt_brev_Douglas_Fernstedt.pdf');
$success_cmd = 'internal copy_sent %R %D';
sub copy_sent {
    my ($root, $pdf) = @_;
    File::Copy::copy($pdf, $sent{$root}) if exists $sent{$root};
    return 0;
}
