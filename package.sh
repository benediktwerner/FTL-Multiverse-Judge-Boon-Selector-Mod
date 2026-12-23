#!/bin/sh

rm "Multiverse Judge Boon Selector.zip"
rm "Multiverse Judge Boon Selector.ftl"
zip -r "Multiverse Judge Boon Selector.zip" data mod-appendix -x \*.DS_Store -x __MACOSX/\*
cp "Multiverse Judge Boon Selector.zip" "/Users/benedikt.werner/Games/FTLHyperspace/mods"
mv "Multiverse Judge Boon Selector.zip" "Multiverse Judge Boon Selector.ftl"
