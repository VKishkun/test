---
title: 'Using Process-srtm for SRTM import'
ann: 'User manual for Process-srtm tool'
forumThread: 1014
related:
  - title: 'SRTM data and its import with Arcinfo Workstation (rus)'
    href: '/qa/srtm/'
---

<b>Process-</b><strong>srtm</strong> - special tool for automating SRTM data import.  [This software](/programs/vb/process-srtm.zip) is the middleman between downloaded SRTM data and Arcinfo Workstation and can be used for any number of SRTM tiles. You'll need Arcinfo Workstation to run the file, which will be created after you run the program.

![](/images/process-srtm-01.gif)

Take into consideration following issues when using Process-srtm:

1. If you're running this software for the first time, you'll need to [download and install software libraries](/programs-eng/#libraries).
2. Process-srtm doesn't process actual SRTM data and doesn't create any new raster data, it is only creating special batch processing file.
3. Process-srtm is the batch file generator, it is creating batch SML file, which is then needed to re run with Arcinfo Workstation, which in turn do the actual work.
4. If you don't have Arcinfo Workstation, using of process-srtm makes no sense.

To start working, you need to obtain SRTM tiles and unpack them into certain directory that need to be selected with the Process-srtm. Press after <strong>Create sml</strong> this.

Process-srtm is doing the following:

1. Rename HGT to BIL
2. Calculate corner coordinates and create header file HDR for each tile
3. Create batch processing file to use with Arcinfo Workstation

Further during SML-file execution, Arcinfo Workstation is doing the following:

1. Import SRTM tiles into GRID format
2. Correct 16-bit values
3. Set NODATA value
4. Merge all grids into single raster
5. Remove temporary files
6. Optional: project grid into needed projection

In depth description of these step [is available here](/qa/srtm/) (rus).

To execute created SML-file in Arcinfo Workstation:

1\. Start Arcinfo Workstation. Set directory with SRTM tiles and generated SML as working directory. To do this enter this command into Arcinfo Workstation command prompt:

```
&workspace full_dir_name_including_path
```

2\. Run SML-file, which is by default located in the same folder with SRTM tiles:

```
&run !process-srtm.sml
```

The result will be single GRID which contains merged and corrected SRTM tiles. This software can be used for any number of SRTM tiles.
