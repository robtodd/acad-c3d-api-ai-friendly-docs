Controls a set of related sample lines, the surfaces they sample, and methods for creating cross sections.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServicesEntity](Entity.md)\
                    [Autodesk.Civil.DatabaseServicesGeoEntity](GeoEntity.md)\
                      Autodesk.Civil.DatabaseServicesSampleLineGroup\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SampleLineGroup : GeoEntity
```

#### VB

```
Public NotInheritable Class SampleLineGroup
	Inherits GeoEntity
```

#### C++

```
public ref class SampleLineGroup sealed : public GeoEntity
```

The SampleLineGroup type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [DefaultSamplineLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5aa2d24b-38d7-eadd-c3e9-97f5c60da4f5.htm) | Gets or sets default sample line label style in the SampleLineGroup. |
|  | [DefaultSamplineStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bf458985-b112-437d-61b2-60ca0c1a508f.htm) | Gets or sets default sample line style in the SampleLineGroup. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [IndividualSectionViewGroup](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/365ff8af-91a5-42af-bd14-cb2c71545454.htm) | Gets the individual SectionViewGorup. |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [MaterialLists](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8d9414f0-9060-ffa1-4e43-f6133a7ac660.htm) | Gets all material lists in the SampleLineGroup. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [ParentAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7813547b-cf4c-27f7-0233-79d039aef504.htm) | Gets the parent alignment Id |
|  | [SectionViewGroups](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/543f8063-865d-9a23-5c09-760e35fb7d8a.htm) | Gets the collection of SectionViewGroup. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm) | Gets or sets the Entity object's style Id.  (Inherited from [Entity](Entity.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9af1af05-2e6a-9970-376a-6d80ed83c868.htm) | Creates a sample line group. |
|  | [GetAvailableSampleLineLabelGroupIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b0b9a7f2-905d-daf8-9e10-a243798663ac.htm) | Gets the ObjectIdCollection of the SampleLineLabelGroup. |
|  | [GetMappingGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14bb422a-311f-fb75-0a5a-3714828eafcf.htm) |  |
|  | [GetMassHaulViewIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/80b5cd47-ea41-d0f7-8638-cbeaa1870c86.htm) | Gets the objectId collection of mass haul views. |
|  | [GetMaterialGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/41f44803-f5b2-ef63-3c87-6038e9ded879.htm) |  |
|  | [GetMaterialNamesInMapping](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7f20125f-41b7-8a26-9ed2-6f793140e8b2.htm) |  |
|  | [GetMaterialSectionSources](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c724641e-fb83-92d3-ae7b-c71a486e354f.htm) | Gets the collection of material sources. |
|  | [GetQTOMappingNames](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/71806357-1e6c-063d-48ee-57bd126506fd.htm) |  |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetSampleLineIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1f547646-d5ce-04c9-b39d-8ba8b3f1edee.htm) | Gets the objectId collection of all sample lines in the sample line group. |
|  | [GetSampleLineIds(Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7246ac3-ced6-f5c3-3690-bb59c1593d25.htm) | Gets the ObjectId collection of sample lines at a specified station in the sample line group. |
|  | [GetSectionSources](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f43ed81d-2ee9-5ba5-1e3f-05c3dcf1403f.htm) | Gets the collection of sources which could be sampled. |
|  | [GetTotalVolumeResultDataForMaterialList](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/824e8e8e-071a-638c-25bb-c7ba2409dc26.htm) |  |
|  | [ReportQuantities](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/81397807-61c6-932c-e86a-a29bd962f190.htm) | Generate quantities report for a group of sample lines. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
