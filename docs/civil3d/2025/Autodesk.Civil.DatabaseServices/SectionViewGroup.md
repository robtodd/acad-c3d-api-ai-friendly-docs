## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSectionViewGroup\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class SectionViewGroup
```

#### VB

```
Public Class SectionViewGroup
```

#### C++

```
public ref class SectionViewGroup
```

The SectionViewGroup type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [IsIndividual](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b0652d24-cd19-a631-e4dd-c9a877050128.htm) | Gets a boolean value which indicates whether current SectionViewGroup is individual SectionViewGroup. |
|  | [LayoutName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/695530cf-5a9f-5735-4c22-0f33c4827b78.htm) | Gets the layout name within template file path which was used to create the current SectionViewGroup. |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/88dc5639-2ba3-df33-04d8-29af5607f23c.htm) | Gets the name of SectionViewGroup. |
|  | [PlotStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/db0b0617-f739-b106-b8c7-27f98e8c59da.htm) | Gets or sets the section view group plot style. |
|  | [SampleLineGroupId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8511fd5d-0189-d698-6db4-afe81dd20123.htm) | Gets the ObjectId of the parent SampleLineGroup. |
|  | [TemplateFilePath](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b1570a75-71f4-4723-a23e-34b422be823f.htm) | Gets the template file path which was used to create the current SectionViewGroup. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetSectionViewIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/246337aa-b32f-9eee-faf0-1476395c97d8.htm) | Gets the objectId collection of all section views attached on SampleLineGroup. |
|  | [ImportLabelSetForSectionsInGroup](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f6e33593-8f51-8ce0-9ee5-3d331d366345.htm) | Import the label objects in the label set to section views in this group |
|  | [UpdateLayout](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6d5b6db5-84ac-ac3b-5e5f-7eafda8ed366.htm) | Update the layout of the current SectionViewGroup to reset the location of section views. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
