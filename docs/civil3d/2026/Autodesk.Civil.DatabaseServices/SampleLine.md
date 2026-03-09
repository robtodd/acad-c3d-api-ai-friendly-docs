Lines used for obtaining elevational information from an existing terrain model or surface for creating profiles and cross sections.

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
                      Autodesk.Civil.DatabaseServicesSampleLine\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SampleLine : GeoEntity
```

#### VB

```
Public NotInheritable Class SampleLine
	Inherits GeoEntity
```

#### C++

```
public ref class SampleLine sealed : public GeoEntity
```

The SampleLine type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [GroupId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2f45cd7d-db4b-a286-ba4e-cc2517eeeb17.htm) | Gets the object id of the sample line group it belongs to. |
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
|  | [LockToStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82728ede-931c-08f7-6f06-adc42d39acd7.htm) | Gets or sets a boolean value which specified whether locks the SampleLine to the station of the alignment. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [Number](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c54a6ffb-2198-7596-fee8-752778a0c293.htm) | Gets the assigned sample line number of sample line. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Station](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9cc24696-d2d5-4d7a-959d-7a178e7848c6.htm) | Gets or sets the station of the sample line. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8daac337-aee6-6394-03c3-2f8846360a5b.htm) | Sets the SampleLine style.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/99df5f21-8dd5-fd45-1efb-ed5b6e329bb7.htm) | Sets the SampleLine style by Name.  (Overrides [EntityStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm)) |
|  | [Vertices](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a98feee9-3737-ca42-974a-6dad775f6d49.htm) | Gets all the vertex points of the sample line. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create(String, ObjectId, Point2dCollection)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1fdbf79a-2a8d-c832-d1ec-7cab208e175b.htm) | Creates a new sample line with specified vertex points. |
|  | [Create(String, ObjectId, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6d7d60b9-e51a-0b57-028f-bb1fb3ac800b.htm) | Creates a new sample line at a specified station. |
|  | [GetMaterialSectionId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e55bdf90-5b4b-912c-ba3b-93c779fc0c09.htm) | Gets MaterialSection objectId by MaterialList GUID and Material GUID. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetSectionId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8e11feaf-f403-6bdc-f21f-90b4f4af0a32.htm) | Gets section objectId generated from the specified source. |
|  | [GetSectionIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bbd6394a-883a-bbdf-a891-ccb280858056.htm) | Gets the objectId collection of all sections attached on this sample line. |
|  | [GetSectionViewIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/29c19757-6916-bff3-c768-7458ef19f25c.htm) | Gets the objectId collection of all section views attached on this sample line. |

## Remarks

Sample Lines are lines placed along an alignment at a specified station interval (or at defined stations of interest,
such as at assemblies of a corridor object), using a specified left and right swath width. SampleLine objects are contained
in SampleLineGroup objects, which organize multiple related sample lines. A SampleLine is used to create a SectionView object,
which displays some or all of the sections sampled at that sample line.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
