A collection of properties used to ensure that labels associated with sections are consistent and to ensure that labels used elsewhere contain distinguishing content.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignStnLabelsDlgTemplate>]\
    [Autodesk.Civil.DatabaseServices.StylesBaseLabelSetItem](BaseLabelSetItem.md)\
      Autodesk.Civil.DatabaseServices.StylesSectionLabelSetItem\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class SectionLabelSetItem : BaseLabelSetItem
```

#### VB

```
Public Class SectionLabelSetItem
	Inherits BaseLabelSetItem
```

#### C++

```
public ref class SectionLabelSetItem : public BaseLabelSetItem
```

The SectionLabelSetItem type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [DimensionAnchorOption](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f3f58238-b0e1-5fcc-222d-c068c867f5e4.htm) | Gets or sets the enumeration value that specifies the location of the anchor used to position dimension lines for certain section view labels. |
|  | [DimensionAnchorValue](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d5e77bd3-5d20-89ae-0529-d631297ae30e.htm) | Gets or Sets the dimension line anchor value to apply using the Dim Anchor Opt. |
|  | [Increment](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/33e1b0b4-854d-10a4-f204-8ecf6ff40cc6.htm) | Gets or sets the increment at which to insert major and minor station labels. |
|  | [LabelStyleId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bec484d5-bbb6-5fe0-3c09-aacb4e194efc.htm) | Gets or Sets the label style object id in the current label set item.  (Inherited from [BaseLabelSetItem](BaseLabelSetItem.md)) |
|  | [LabelStyleName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/808aa0db-ba44-5075-ddf9-f05521cac93b.htm) | Gets or Sets the label style name in the current label set item.  (Inherited from [BaseLabelSetItem](BaseLabelSetItem.md)) |
|  | [LabelStyleType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/545a6522-ce6c-541a-dbd9-e0cc7366a192.htm) | Gets the label type in the current label set item.  (Inherited from [BaseLabelSetItem](BaseLabelSetItem.md)) |
|  | [StaggerLabel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/763b12cc-ce5e-96c8-85f6-0dbe36242d5a.htm) | Gets or Sets an enumeration value that specifies the stagger type. |
|  | [StaggerLineHeight1](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b1310191-b433-802f-86ba-57518cc25caa.htm) | Gets or Sets the first stagger line height. |
|  | [StaggerLineHeight2](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b5db7251-d924-6086-e2f3-86a043eea95e.htm) | Gets or Sets the second stagger line height. |
|  | [Weeding](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6e6c4b45-1a5b-0be4-4f47-6c2997025518.htm) | Gets or Sets the label exclusion distance for grade break labels only. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
