Object used to change the style or label set for a section.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]\
    [Autodesk.Civil.DatabaseServicesGraphOverride](GraphOverride.md)\
      Autodesk.Civil.DatabaseServicesSectionOverride\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SectionOverride : GraphOverride
```

#### VB

```
Public NotInheritable Class SectionOverride
	Inherits GraphOverride
```

#### C++

```
public ref class SectionOverride sealed : public GraphOverride
```

The SectionOverride type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Draw](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/93866e8b-48aa-c35d-a64e-dbda9a28b14b.htm) | Gets or sets whether this entity will be drawn in the graph.  (Inherited from [GraphOverride](GraphOverride.md)) |
|  | [OverrideStyleId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5844472a-c5f9-6962-d87d-a842cea2a01f.htm) | Sets the override style of the entity.  (Overrides [GraphOverrideOverrideStyleId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/686ee7af-4fa3-5faf-5b91-9b62fb9c9554.htm)) |
|  | [OverrideStyleName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1f4af1a3-7b89-cb0f-6e65-072ab4bffed2.htm) | Sets the override style of the entity.  (Overrides [GraphOverrideOverrideStyleName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5dafe05e-2c18-5ee0-efcd-08c27aca1260.htm)) |
|  | [SectionId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/25388706-52d7-08a8-2554-7ca92a14d24c.htm) | Gets the ObjectId of the section. |
|  | [SectionName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4976a4e1-ef86-6d9f-ce05-43f000da09bc.htm) | Gets the name of the section. |
|  | [UseOverrideStyle](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6f37bf64-736f-a050-7f0c-20dd913df2a5.htm) | Gets or sets whether to override style for the display of the entity.  (Inherited from [GraphOverride](GraphOverride.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetSectionLabelGroupIds](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c64822ff-0cc2-f676-41b5-dad6fd98425b.htm) | Gets the ObjectIdCollection of the section's label group. |
|  | [ImportLabelSet](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f7a9f302-9b8d-365d-43d8-2d427a135a50.htm) | Import labels from section label set to section view. |

## Remarks

Each SectionOverride object represents an individual section in a section view.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
